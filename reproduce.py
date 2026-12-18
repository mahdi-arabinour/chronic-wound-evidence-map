"""Validate the study codes and export eleven plots to outputs/."""
import os, sys, subprocess
from pathlib import Path
root = Path(__file__).resolve().parent
out = root / 'outputs'
env = dict(os.environ, SOURCE_DATE_EPOCH='1797465600', PYTHONOPTIMIZE='0')
for name in ['verify', 'rebuild_from_study_coding', 'render_revised_si_heatmaps']:
    args = [] if name == 'verify' else ['--out', str(out)]
    subprocess.run([sys.executable, str(root / 'code' / (name + '.py')), *args], check=True, env=env)
for i in range(1, 12):
    for ext in ('svg','png'):
        if not (out / f'Figure_S{i}.{ext}').stat().st_size:
            raise RuntimeError('Incomplete output')
print('Verified 11 PNG and 11 SVG files in outputs/')
