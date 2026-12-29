"""Run prepare_layer.py on every layer of every vector file in a folder.

    python3 batch_prepare.py INPUT_FOLDER OUTPUT_FOLDER [--crs EPSG:32638]

Run it with QGIS's Python (on Windows: OSGeo4W Shell). The command line tool is found
automatically; set the QGIS_PROCESS environment variable if it is somewhere else.
"""
import argparse
import csv
import os
import shutil
import subprocess
import sys
from pathlib import Path

from osgeo import ogr

ogr.DontUseExceptions()   # a broken file is reported, not fatal

SCRIPT = Path(__file__).resolve().with_name('prepare_layer.py')
EXTENSIONS = {'.gpkg', '.shp', '.geojson'}


def qgis_process():
    names = [os.environ.get('QGIS_PROCESS'), 'qgis_process', 'qgis_process-qgis', 'qgis_process-qgis-ltr']
    for name in names:
        if name and shutil.which(name):
            return shutil.which(name)
    sys.exit('qgis_process not found: set the QGIS_PROCESS environment variable')


def layers(folder):
    """Yield (file, layer name) for every layer with geometry; name None if the file cannot be opened."""
    for path in sorted(folder.iterdir()):
        if path.suffix.lower() not in EXTENSIONS:
            continue
        data = ogr.Open(str(path))
        if data is None:
            yield path, None
            continue
        for layer in data:
            if layer.GetGeomType() != ogr.wkbNone:
                yield path, layer.GetName()


def main():
    parser = argparse.ArgumentParser(description=__doc__.splitlines()[0])
    parser.add_argument('source', type=Path)
    parser.add_argument('target', type=Path)
    parser.add_argument('--crs', default='EPSG:32638')
    args = parser.parse_args()

    tool = qgis_process()
    found = list(layers(args.source))
    if not found:
        sys.exit(f'no vector layers in {args.source}')
    args.target.mkdir(parents=True, exist_ok=True)

    report = []
    for number, (path, name) in enumerate(found, 1):
        if name is None:
            report.append({'file': path.name, 'layer': '', 'status': 'failed', 'message': 'cannot open the file'})
            print(f'[{number}/{len(found)}] {path.name} -> failed: cannot open the file')
            continue
        output = args.target / f'{path.stem}_{name}.gpkg' if path.stem != name else args.target / f'{name}.gpkg'
        source = f'{path.resolve()}|layername={name}'
        done = subprocess.run([tool, 'run', str(SCRIPT), '--', f'INPUT={source}', f'TARGET_CRS={args.crs}',
                               f'OUTPUT={output.resolve()}'], capture_output=True, text=True, errors='replace')
        ok = done.returncode == 0 and output.exists()
        lines = [line for line in (done.stderr + done.stdout).splitlines() if line.strip()]
        message = '' if ok else (lines[-1] if lines else f'exit code {done.returncode}')
        report.append({'file': path.name, 'layer': name, 'status': 'ok' if ok else 'failed', 'message': message})
        print(f'[{number}/{len(found)}] {path.name} : {name} -> {report[-1]["status"]} {message}')

    with open(args.target / 'report.csv', 'w', newline='', encoding='utf-8-sig') as handle:
        writer = csv.DictWriter(handle, fieldnames=['file', 'layer', 'status', 'message'])
        writer.writeheader()
        writer.writerows(report)
    failed = sum(row['status'] == 'failed' for row in report)
    print(f'done: {len(report) - failed} ok, {failed} failed; report: {args.target / "report.csv"}')
    sys.exit(1 if failed else 0)


if __name__ == '__main__':
    main()
