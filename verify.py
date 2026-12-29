import csv, hashlib
from pathlib import Path
base = Path(__file__).resolve().parent
def rows(name):
    with (base/'metadata'/name).open(encoding='utf-8-sig') as f:
        return list(csv.DictReader(f, delimiter='\t'))
entries = (base/'SHA256SUMS').read_text().splitlines()
if not (base/'raw').is_dir():
    entries = [e for e in entries if '  raw/' not in e]
for entry in entries:
    digest, name = entry.split('  ', 1)
    if hashlib.sha256((base/name).read_bytes()).hexdigest() != digest:
        raise ValueError(name)
libs = rows('SRA.tsv')
ids = {r['sample_name'] for r in libs}
assert len(ids) == len(libs) == 24
assert ids == {r['*sample_name'] for r in rows('BioSample.tsv')}
if not (base/'raw').is_dir():
    print(len(entries), 'repository checksums OK. Download Release files to raw/ to verify reads.')
    raise SystemExit(0)
files = {f.name for f in (base/'raw').iterdir()}
assert len(files) == 48
for r in libs:
    for i, col in enumerate(['filename','filename2'], 1):
        assert r[col] in files and r[col].endswith('_'+r['sample_name']+'.raw_'+str(i)+'.fq.gz')
print(len(entries), 'checksums OK, 24 libraries, 48 files')
