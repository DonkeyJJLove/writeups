"""Verify a research ZIP, or restore one experiment from its declared objects."""
import argparse
import hashlib
import json
from pathlib import Path, PurePosixPath
import shutil
import zipfile

def safe_name(name):
    p=PurePosixPath(name)
    if p.is_absolute() or '..' in p.parts or '\\' in name or ':' in name:
        raise ValueError(f'Unsafe archive path: {name}')
    return p

def main():
    parser=argparse.ArgumentParser(description=__doc__)
    parser.add_argument('archive',type=Path)
    parser.add_argument('--experiment')
    parser.add_argument('--output',type=Path)
    args=parser.parse_args()
    if bool(args.experiment)!=bool(args.output):
        parser.error('Supply both --experiment and --output to restore files')
    with zipfile.ZipFile(args.archive) as z:
        names=z.namelist()
        if len(names)!=len(set(names)):
            raise ValueError('Duplicate ZIP member names')
        for n in names:
            safe_name(n)
        if z.testzip() is not None:
            raise ValueError('Bad ZIP member')
        verified=set()
        for line in z.read('SHA256SUMS.txt').decode().splitlines():
            target,n=line.split('  ',1)
            if n in verified:
                raise ValueError('Duplicate checksum entry')
            with z.open(n) as stream:
                if hashlib.file_digest(stream,'sha256').hexdigest()!=target:
                    raise ValueError(f'SHA-256 mismatch: {n}')
            verified.add(n)
        if verified != set(names)-{'SHA256SUMS.txt'}:
            raise ValueError('Checksum inventory is incomplete')
        print(f'Verified {len(verified)} ZIP members')
        if args.experiment:
            manifest=json.loads(z.read('MANIFEST.json'))
            entries=[a for a in manifest['artifacts'] if a['experiment_id']==args.experiment]
            if not entries:
                raise ValueError('Unknown experiment')
            if args.output.exists() and any(args.output.iterdir()):
                raise ValueError('Restore into an empty directory')
            args.output.mkdir(parents=True,exist_ok=True)
            written=set()
            for a in entries:
                name=safe_name(a['name'])
                if not a.get('storage_path'):
                    print(a['publication'],a['name'],a.get('locations',[{}])[0].get('url',''))
                    continue
                dest=args.output/name
                if dest in written:
                    if hashlib.file_digest(dest.open('rb'),'sha256').hexdigest()!=a['sha256']:
                        raise ValueError('Two distinct files have the same restore path')
                    continue
                dest.parent.mkdir(parents=True,exist_ok=True)
                with z.open(a['storage_path']) as src, dest.open('xb') as dst:
                    shutil.copyfileobj(src,dst)
                written.add(dest)
                print(dest)
if __name__=='__main__':
    main()
