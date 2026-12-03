"""Build the portable master v2 from the verified v1 and the files at this checkout."""
import argparse
import hashlib
import json
from pathlib import Path
import shutil
import tempfile
from zipfile import ZipFile, ZipInfo, ZIP_STORED

HERE = Path(__file__).resolve().parent
REPO = HERE.parents[3]
FIXED_TIME = (2026, 12, 3, 0, 0, 0)

def checksum(path):
    with path.open('rb') as stream:
        return hashlib.file_digest(stream, 'sha256').hexdigest()

def member(name):
    info = ZipInfo(name, date_time=FIXED_TIME)
    info.create_system = 3
    info.external_attr = 0o100644 << 16
    info.compress_type = ZIP_STORED
    return info

def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument('v1', type=Path)
    parser.add_argument('output', type=Path)
    args = parser.parse_args()
    catalog = json.loads((HERE / 'ELEMENTY.json').read_bytes())
    checks = {}
    seen = set()
    with tempfile.TemporaryDirectory(dir=args.output.parent) as tmp:
        result = Path(tmp) / 'master.zip'
        with ZipFile(result, 'w') as archive:
            for part in catalog['packages']:
                path = args.v1 if part['id'] == 'MASTER-V1' else REPO / part['repo_path']
                name = part['member']
                if path.stat().st_size != part['bytes'] or checksum(path) != part['sha256']:
                    raise ValueError(f'Unexpected source bytes in {name}')
                if name in checks or part['sha256'] in seen:
                    raise ValueError(f'Duplicate payload or path in {name}')
                seen.add(part['sha256'])
                with path.open('rb') as src, archive.open(member(name), 'w') as dest:
                    shutil.copyfileobj(src, dest, length=1024 * 1024)
                checks[name] = part['sha256']
            for name in catalog['documents']:
                data = (HERE / 'master' / name).read_bytes()
                archive.writestr(member(name), data)
                checks[name] = hashlib.sha256(data).hexdigest()
            sums = ''.join(f'{checks[name]}  {name}\n' for name in sorted(checks))
            archive.writestr(member('SHA256SUMS.txt'), sums.encode())
        if args.output.exists() and checksum(args.output) != checksum(result):
            raise FileExistsError('Destination contains a different archive')
        if not args.output.exists():
            result.replace(args.output)
    print(checksum(args.output), args.output.name, args.output.stat().st_size)

if __name__ == '__main__':
    main()
