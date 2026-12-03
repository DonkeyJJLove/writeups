from pathlib import Path
import collections,csv,gzip,io,itertools,json,zipfile
base=Path(__file__).parent
before='Meta_BOM_AI_2M_przed_1_2_0.zip';after='Meta_BOM_AI_2M_po_1_2_1.zip'
out={}
with zipfile.ZipFile(base/'library'/before) as a, zipfile.ZipFile(base/'library'/after) as b:
 for k in sorted(x for x in a.namelist() if x.endswith('.csv.gz')):
  n=0;mismatch=0;counts=[collections.Counter(),collections.Counter()]
  with gzip.GzipFile(fileobj=a.open(k)) as s, gzip.GzipFile(fileobj=b.open(k)) as t:
   aa=csv.reader(io.TextIOWrapper(s));bb=csv.reader(io.TextIOWrapper(t));heads=[next(aa),next(bb)]
   cols=[[h.index(f) for f in ('id','input_hash','correct')] for h in heads]
   for l,r in itertools.zip_longest(aa,bb):
    n+=1
    if l is None or r is None: mismatch+=1; continue
    mismatch+=any(l[cols[0][j]]!=r[cols[1][j]] for j in (0,1))
    counts[0][l[cols[0][2]]]+=1;counts[1][r[cols[1][2]]]+=1
  out[k]=dict(pairs=n,input_or_id_mismatches=mismatch,before_correct_values=counts[0],after_correct_values=counts[1])
(base/'paired_audit.json').write_text(json.dumps(out,indent=2))
