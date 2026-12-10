#!/usr/bin/env python3
"""Reproduce the fixed local amplification experiment once in a new directory."""
import argparse, json, subprocess, sys
from pathlib import Path

def main():
    p=argparse.ArgumentParser(description=__doc__)
    p.add_argument('--out',type=Path,required=True,help='new output directory')
    args=p.parse_args(); root=Path(__file__).resolve().parent
    out=args.out.resolve();out.mkdir(parents=True,exist_ok=False)
    binary=out/'poc';results=out/'results'
    commands=[
        ['g++','-std=c++20','-O3','-Wall','-Wextra','-pedantic',str(root/'poc.cpp'),'-o',str(binary)],
        [str(binary),'--suite','main','--out',str(results)],
        [sys.executable,str(root/'validate.py'),'--output',str(results),'--report',str(out/'validation.json')],
        [sys.executable,str(root/'analyze.py'),'--results',str(results),'--out',str(out/'analysis')],
    ]
    receipt={'completed':False,'commands':[],'network':False}
    rp=out/'run_receipt.json'
    for i,command in enumerate(commands):
        with (out/f'step_{i+1}.log').open('w') as log:
            try:
                r=subprocess.run(command,cwd=root,stdout=log,stderr=subprocess.STDOUT,timeout=240,check=False)
                item={'argv':command,'returncode':r.returncode}
            except subprocess.TimeoutExpired:
                item={'argv':command,'returncode':None,'timeout_seconds':240}
        receipt['commands'].append(item);rp.write_text(json.dumps(receipt,indent=2)+'\n')
        if item['returncode']!=0:raise SystemExit(f'Stopped at step {i+1}. Logs and results retained in {out}')
        print(f'Completed {i+1}/{len(commands)}',flush=True)
    receipt['completed']=True;rp.write_text(json.dumps(receipt,indent=2)+'\n')
    print(f'Finished fixed experiment: {out}')

if __name__=='__main__':main()
