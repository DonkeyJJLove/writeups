#!/usr/bin/env python3
"""Package the completed fixed experiment and check archive integrity."""
import hashlib
import json
from pathlib import Path
import zipfile

root = Path(__file__).resolve().parent
top = [
    'README.md', 'README_ENGINE.md', 'PROTOKOL.md', 'DOWOD_I_AUDYT.md',
    'Raport_POC_amplifikacji_2026-12-10.md',
    'Artykul_POC_amplifikacji_2026-12-10.md',
    'poc.cpp', 'run_poc.py', 'validate.py', 'analyze.py',
    'build_evidence.py', 'create_package.py',
    'environment.json', 'protocol_receipt.json', 'code_receipt.json',
    'execution_receipt.json', 'validation_main.json',
    'WYNIKI_KLUCZOWE.json', 'sources.json', 'main_stdout.log',
    'smoke_output/validation_report.json',
]
files = [root / name for name in top]
for folder in ['results', 'analysis']:
    files.extend(p for p in (root / folder).rglob('*') if p.is_file())
files = sorted(files, key=lambda p: str(p.relative_to(root)))
assert all(p.is_file() for p in files)
manifest = ''.join(hashlib.sha256(p.read_bytes()).hexdigest() + '  ' +
                   str(p.relative_to(root)) + '\n' for p in files)
(root / 'SHA256SUMS').write_text(manifest)
files.append(root / 'SHA256SUMS')
target = root.parent / 'POC_amplifikacji_2026-12-10.zip'
with zipfile.ZipFile(target, 'w', compression=zipfile.ZIP_DEFLATED,
                     compresslevel=6) as archive:
    for path in files:
        archive.write(path, 'poc_amplifikacji/' + str(path.relative_to(root)))
with zipfile.ZipFile(target) as archive:
    assert archive.testzip() is None
    assert len(archive.namelist()) == len(files)
receipt = {
    'archive': str(target), 'files': len(files),
    'uncompressed_bytes': sum(p.stat().st_size for p in files),
    'archive_bytes': target.stat().st_size,
    'sha256': hashlib.sha256(target.read_bytes()).hexdigest(),
    'zip_integrity': 'PASS',
}
(root / 'package_receipt.json').write_text(json.dumps(receipt, indent=2) + '\n')
print(json.dumps(receipt, indent=2))
