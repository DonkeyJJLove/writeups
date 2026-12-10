#!/usr/bin/env python3
"""Build a compact, traceable selection of the completed fixed experiment."""
import csv
import hashlib
import json
from pathlib import Path

ROOT = Path(__file__).resolve().parent
with (ROOT / 'analysis/configuration_summary.csv').open() as stream:
    rows = list(csv.DictReader(stream))
summary = json.loads((ROOT / 'analysis/summary.json').read_text())
validation = json.loads((ROOT / 'validation_main.json').read_text())
assert validation['status'] == 'PASS'

def number(value):
    if value == '':
        return None
    result = float(value)
    return int(result) if result.is_integer() else result

def select(k, event, q, method):
    candidates = [r for r in rows if r['K'] == str(k) and r['event'] == event
                  and r['Q'] == str(q) and r['method'] == method]
    assert len(candidates) == 1
    row = candidates[0]
    metrics = {name: number(value) for name, value in row.items()
               if name not in {'K', 'event', 'Q', 'method'} and value != ''}
    return {'filter': {'K': k, 'event': event, 'Q': q, 'method': method,
                       'phase': 'measured', 'seed': 'all three protocol seeds'},
            'sample_n': int(row['n']), 'metrics': metrics}

methods = ['EAGER_INDEXED', 'DIRECT_FACTORED', 'VERSION_LAZY']
evidence = {
    'title': 'PoC amplifikacji pracy po zmianie uprawnień',
    'date': '2026-12-10',
    'units': {'time': 'nanoseconds', 'counts': 'logical operations or records'},
    'interpretation': {
        'sample': '51 pooled observations: 17 trials for each of three seeds',
        'horizon': 'per-trial update time plus whole query-block time; not request latency',
        'R_over_U': 'authorization reevaluations per changed source fact, not CPU ratio',
        'validation_scope': 'Python validates full exports; C++ checks all timed/counting answers',
    },
    'scaling_q0': [select(k, 'SHARED_REVOKE', 0, 'EAGER_INDEXED')
                   for k in [64, 1024, 16384]],
    'largest_case': [select(16384, 'SHARED_REVOKE', q, method)
                     for q in [0, 64, 65536] for method in methods],
    'controls_q0': [select(16384, event, 0, 'EAGER_INDEXED')
                    for event in ['LOCAL_DENY', 'UNUSED_REVOKE', 'NOOP']],
    'clock_calibration': summary['clock_calibration'],
    'method_totals_measured_trials': summary['method_totals'],
    'validation_status': validation['status'],
    'validation_totals': validation['totals'],
    'execution': json.loads((ROOT / 'execution_receipt.json').read_text()),
    'environment': json.loads((ROOT / 'environment.json').read_text()),
    'backing_files': {},
}
for name in ['results/measurements.csv', 'results/counters.csv',
             'results/reference.csv', 'results/audit.csv', 'results/init.csv',
             'results/data_init.csv', 'results/clock_calibration.csv',
             'analysis/configuration_summary.csv', 'analysis/case_summary.csv',
             'validation_main.json', 'PROTOKOL.md', 'poc.cpp']:
    path = ROOT / name
    evidence['backing_files'][name] = {
        'sha256': hashlib.sha256(path.read_bytes()).hexdigest(),
        'bytes': path.stat().st_size,
    }
(ROOT / 'WYNIKI_KLUCZOWE.json').write_text(
    json.dumps(evidence, ensure_ascii=False, indent=2) + '\n')
print('Saved WYNIKI_KLUCZOWE.json with selectors, counts, times and source hashes.')
