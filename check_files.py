"""Check the original package before running the reconstruction."""
from hashlib import sha256
from pathlib import Path
root = Path(__file__).resolve().parent
entries = (root / 'SHA256SUMS').read_text(encoding='utf-8').splitlines()
for line in entries:
    expected, path = line.split('  ', 1)
    if sha256((root / path).read_bytes()).hexdigest() != expected:
        raise SystemExit(f'Checksum mismatch: {path}')
print(f'Validated {len(entries)} files.')
