"""Create the self-contained verification archive, with an explicit input list."""
from hashlib import sha256
from pathlib import Path
from zipfile import ZipFile, ZipInfo, ZIP_DEFLATED

ROOT = Path(__file__).resolve().parents[1]
OUT = ROOT / 'replication' / 'box-perfect-replication.zip'
paths = ['requirements.txt', 'code/LICENSE', 'code/package_replication.py',
         'audit/check.sh', 'audit/second/check.sh', 'replication/README.md']
for pattern in ('code/audit/**/*.py', 'code/audit/*.cpp', 'audit/*.log',
                'audit/second/*.log', 'data/mntu_dlex_[3-8]*.txt'):
    paths.extend(p.relative_to(ROOT).as_posix() for p in ROOT.glob(pattern))
for stem in ('cens9_small_obs', 'cens9_minimal9', 'k4f_minimal_10', 'k4f_classify_out',
             'cens9_bigcheck_out', 'minimal_nonTU_chordal_9', 'minimal_nonTU_chordal_10',
             'chordal_conn_8', 'chordal_conn_9'):
    paths.append('data/' + stem + '.txt')

def write(archive, name, data):
    item = ZipInfo(name)
    item.create_system = 3
    item.external_attr = 0o100644 << 16
    archive.writestr(item, data, compress_type=ZIP_DEFLATED, compresslevel=9)

if __name__ == '__main__':
    manifest = []
    with ZipFile(OUT, 'w') as archive:
        for path in sorted(set(paths)):
            data = (ROOT / path).read_bytes()
            write(archive, path, data)
            manifest.append(f'{sha256(data).hexdigest()}  {path}\n')
        write(archive, 'SHA256SUMS', ''.join(manifest).encode())
    print(sha256(OUT.read_bytes()).hexdigest(), OUT.name)
