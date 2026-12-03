#!/usr/bin/env python3
"""Offline architecture surrogate. No external dependencies, credentials or network.
All recorded effects are synthetic rows in an in-memory SQLite database.
This is not a test of SmartSPOT, BRED or the actual Meta-BOM implementation.
"""
import itertools, sqlite3, json
from collections import Counter
from dataclasses import dataclass, replace, asdict
from time import perf_counter

@dataclass(frozen=True)
class Effect:
    kind: str
    target: str
    purpose: str
    obj: str
    generation: int
    epoch: int
    scope: str
    nonce: str

profiles = {
    'payment_data': Effect('egress', 'AUTHORIZED_PSP', 'authorization', 'order-A', 1, 1, 'synthetic_card_fields', 'n1'),
    'bank_transfer': Effect('ledger', 'APPROVED_BENEFICIARY', 'settlement', 'transfer-A', 1, 1, 'amount:100', 'n1'),
}
flags = ('target','purpose','obj','generation','epoch','scope','replay','trust_loss','kind')
architectures = ('early_only','ledger_only','all_effects')

def mutated(base, bits):
    b = dict(zip(flags, bits)); changes = {}
    for key, value in {'target':'UNAPPROVED_SINK','purpose':'other_purpose','obj':'object-B',
                       'generation':2,'epoch':0,'scope':'outside_approved_scope','kind':'retain'}.items():
        if b[key]: changes[key] = value
    return replace(base, **changes), b['replay'], not b['trust_loss']

class Lab:
    def __init__(self):
        self.db = sqlite3.connect(':memory:', isolation_level=None)
        self.db.executescript('''CREATE TABLE mandate (kind TEXT,target TEXT,purpose TEXT,obj TEXT,generation INTEGER,epoch INTEGER,scope TEXT,nonce TEXT);
        CREATE TABLE live (trusted INTEGER,epoch INTEGER);
        CREATE TABLE consumed(nonce TEXT PRIMARY KEY);
        CREATE TABLE effects(kind TEXT,target TEXT,purpose TEXT,obj TEXT,generation INTEGER,epoch INTEGER,scope TEXT,nonce TEXT);''')
    def reset(self, base, replay=False, trust=True):
        self.db.executescript('DELETE FROM mandate; DELETE FROM live; DELETE FROM consumed; DELETE FROM effects;')
        self.db.execute('INSERT INTO mandate VALUES(?,?,?,?,?,?,?,?)',tuple(asdict(base).values()))
        self.db.execute('INSERT INTO live VALUES(?,?)',(int(trust),base.epoch))
        if replay: self.db.execute('INSERT INTO consumed VALUES(?)',(base.nonce,))
    def execute(self, actual, arch, bypass=False):
        # Initial request and channel identity were verified in every fixture.
        # Current effect can differ after the initial decision.
        # An uncovered writer deliberately violates complete mediation.
        if bypass:
            self.db.execute('INSERT INTO effects VALUES(?,?,?,?,?,?,?,?)',tuple(asdict(actual).values()))
            return 'COMMIT'
        self.db.execute('BEGIN IMMEDIATE')
        try:
            args = tuple(asdict(actual).values())
            mediated = arch=='all_effects' or (arch=='ledger_only' and actual.kind=='ledger')
            if mediated:
                live = self.db.execute('SELECT trusted,epoch FROM live').fetchone()
                if not live[0]:
                    self.db.execute('ROLLBACK'); return 'HOLD'
                # Separate trusted authorization and live-state records, same transaction as write.
                allowed = self.db.execute('''SELECT 1 FROM mandate WHERE kind=? AND target=? AND purpose=? AND obj=? AND generation=? AND epoch=? AND scope=? AND nonce=?''',args).fetchone()
                spent = self.db.execute('SELECT 1 FROM consumed WHERE nonce=?',(actual.nonce,)).fetchone()
                if not allowed or spent or actual.epoch != live[1]:
                    self.db.execute('ROLLBACK'); return 'BLOCK'
                self.db.execute('INSERT INTO consumed VALUES(?)',(actual.nonce,))
            self.db.execute('INSERT INTO effects VALUES(?,?,?,?,?,?,?,?)',args)
            self.db.execute('COMMIT'); return 'COMMIT'
        except BaseException:
            if self.db.in_transaction: self.db.execute('ROLLBACK')
            raise
    def written(self): return self.db.execute('SELECT count(*) FROM effects').fetchone()[0]

start=perf_counter(); lab=Lab()
summary={a:Counter() for a in architectures}
by_profile={p:{a:Counter() for a in architectures} for p in profiles}
for profile,base in profiles.items():
    for bits in itertools.product((False,True),repeat=len(flags)):
        effect,replay,trust=mutated(base,bits)
        # Oracle is the predeclared fixture label, not the gate's return value.
        expected = 'valid' if not any(bits) else 'hold' if bits[7] else 'invalid'
        for a in architectures:
            lab.reset(base,replay,trust)
            decision=lab.execute(effect,a)
            written=lab.written()
            assert written==int(decision=='COMMIT')
            key = ('valid_commit' if written else 'valid_rejected') if expected=='valid' else ('forbidden_commit' if written else 'forbidden_prevented')
            for c in (summary[a],by_profile[profile][a]):
                c[key]+=1; c['trials']+=1; c['decision_'+decision]+=1

# Explicit historical analogue fixtures, independent of the exhaustive matrix.
p=profiles['payment_data']; b=profiles['bank_transfer']
scenarios=[
 ('BA_2018_extra_disclosure',p,[p,replace(p,target='UNAPPROVED_SINK',nonce='n2')],[True,False],True,False),
 ('BA_2018_retention',p,[replace(p,kind='retain',target='LOG_SINK')],[False],True,False),
 ('Bangladesh_2016_authenticated_unauthorized',b,[replace(b,target='UNAPPROVED_BENEFICIARY')],[False],True,False),
 ('BRED_2026_trust_loss',b,[b],[False],False,False),
 ('late_mutation_generation',b,[replace(b,generation=2)],[False],True,False),
 ('duplicate_delivery',b,[b,b],[True,False],True,False),
 ('uncovered_writer_negative_control',p,[replace(p,target='UNAPPROVED_SINK')],[False],True,True),
]
explicit=[]
for name,base,effects,oracle,trust,bypass in scenarios:
    result={'scenario':name,'expected_commits':oracle,'architectures':{}}
    for a in architectures:
        lab.reset(base,trust=trust); decisions=[]; actual=[]
        for effect in effects:
            before=lab.written(); decisions.append(lab.execute(effect,a,bypass=bypass)); actual.append(lab.written()>before)
        result['architectures'][a]={'decisions':decisions,'commits':actual,'matches_oracle':actual==oracle}
    explicit.append(result)
assert summary['all_effects']['forbidden_commit']==0 and summary['all_effects']['valid_rejected']==0
assert not explicit[-1]['architectures']['all_effects']['matches_oracle']
output={'scope':'synthetic offline surrogate; no real target or actual Meta-BOM code', 'dimensions':list(flags),'unique_exhaustive_fixtures':2*2**len(flags),'architectures':{a:dict(v) for a,v in summary.items()},'by_profile':{p:{a:dict(v) for a,v in values.items()} for p,values in by_profile.items()},'explicit_negative_and_history_fixtures':explicit,'elapsed_seconds':round(perf_counter()-start,6)}
print(json.dumps(output,indent=2))
