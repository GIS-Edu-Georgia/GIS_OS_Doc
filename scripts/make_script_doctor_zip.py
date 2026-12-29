"""Pack plugins/script_doctor into the ZIP offered on the site (same bytes on every run)."""
import zipfile
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
SOURCE = ROOT / 'plugins' / 'script_doctor'
TARGET = ROOT / 'docs/Programming/PyQGIS/sample_data/topic_13/script_doctor.zip'

with zipfile.ZipFile(TARGET, 'w') as archive:
    for path in sorted(SOURCE.glob('*')):
        if path.suffix in ('.py', '.txt'):
            info = zipfile.ZipInfo(f'script_doctor/{path.name}', (2026, 1, 1, 0, 0, 0))
            info.external_attr = 0o644 << 16
            archive.writestr(info, path.read_bytes(), zipfile.ZIP_DEFLATED)
print(TARGET)
