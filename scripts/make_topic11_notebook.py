"""მე-11 თემის notebook-ის აწყობა (უჯრები აქ რედაქტირდება).

გაშვება:  python3 scripts/make_topic11_notebook.py
შედეგებიანი ვერსიისთვის შემდეგ (QGIS + jupyterlab + geemap გარემოში):
          jupyter nbconvert --to notebook --execute --inplace <notebook>
"""
import json
import os

CELLS = []


def md(text):
    CELLS.append(('markdown', text.strip('\n')))


def code(text):
    CELLS.append(('code', text.strip('\n')))


md(r'''
# რასტრული მონაცემის სტატისტიკა PyQGIS-ით, ვიზუალიზაცია geemap-ით

**თემა XI** · გეოსაინფორმაციო სისტემების პროგრამირება

საქართველოს სასიმაღლო მოდელზე ვპასუხობთ კითხვებს:

1. რა სიმაღლეები ახასიათებს ქვეყანას: მინიმუმი, მაქსიმუმი, საშუალო, მედიანა, კვანტილები?
2. ტერიტორიის რა ნაწილია თითო სიმაღლებრივ სარტყელში?
3. რით განსხვავდება რეგიონები და მუნიციპალიტეტები ერთმანეთისგან?

```mermaid
flowchart LR
    A[DEM რასტრი] --> B[ბენდის სტატისტიკა]
    A --> C[ჰისტოგრამა]
    A --> D[სიმაღლებრივი სარტყლები]
    A --> E[ზონალური სტატისტიკა]
    P[რეგიონები, მუნიციპალიტეტები] --> E
    D --> F[geemap რუკა]
    E --> F
    E --> G[CSV ანგარიში]
```

> **geemap და Google Earth Engine.** geemap თავიდან Earth Engine-ისთვის შეიქმნა, მაგრამ მისი რუკა ადგილობრივ მონაცემებთანაც მუშაობს: `ee_initialize=False` პარამეტრით **ანგარიში და ავტორიზაცია არ გჭირდება**.
''')

md(r'''
## მონაცემების წყაროები

| მონაცემი | წყარო | ბმული |
|---|---|---|
| სიმაღლეები (DEM) | NASA SRTM, 1 arc-second (SRTMGL1), საჯარო საკუთრება | [NASA Earthdata](https://www.earthdata.nasa.gov/data/catalog/lpcloud-srtmgl1-003), [DOI](https://doi.org/10.5067/MEASURES/SRTM/SRTMGL1.003) |
| რეგიონების და მუნიციპალიტეტების საზღვრები | © OpenStreetMap contributors ([ODbL](https://www.openstreetmap.org/copyright)), 2026-10-13-ის ამონაწერი | [Geofabrik: Georgia](https://download.geofabrik.de/europe/georgia.html) |
| საბაზო რუკა | Esri World Shaded Relief (მხოლოდ ფონი) | [ArcGIS სერვისი](https://server.arcgisonline.com/ArcGIS/rest/services/World_Shaded_Relief/MapServer) |

საზღვრები დამუშავებულია სასწავლოდ: აფხაზეთი და შიდა ქართლი საქართველოს ტერიტორიის შემადგენელი ნაწილებია.

**დოკუმენტაცია:** [geemap](https://geemap.org), [PyQGIS Developer Cookbook](https://docs.qgis.org/latest/en/docs/pyqgis_developer_cookbook/), [Processing ალგორითმები](https://docs.qgis.org/latest/en/docs/user_manual/processing_algs/).

**ინსტალაცია:** [Jupyter Notebook-ისა და QGIS plugin-ის დაყენება](installation.md).
''')

md(r'''
## გარემოს მომზადება

```bash
python3 -m venv --system-site-packages ~/qgis-jupyter
~/qgis-jupyter/bin/pip install jupyterlab geemap "numpy<2" "matplotlib-inline<0.2"
~/qgis-jupyter/bin/jupyter lab
```

ვერსიების შეზღუდვები საჭიროა, როცა სისტემის QGIS ძველ NumPy-სა და Matplotlib-ს იყენებს (მაგ. Ubuntu 24.04): ახალი ვერსიები მათ ვერ ეთავსება. Windows-ზე გახსენი **OSGeo4W Shell** და გაუშვი `python -m pip install jupyterlab geemap`.

QGIS-ის **Notebook** plugin-ში ინტერაქტიული რუკა არ ჩანს, ამიტომ `show_map()` HTML ფაილს ბრაუზერში ხსნის.
''')

code(r'''
# მხოლოდ Google Colab-ისთვის (სხვაგან ეს უჯრა არაფერს აკეთებს): QGIS-ის დაყენება.
# პირველ გაშვებას რამდენიმე წუთი სჭირდება და სესია თავიდან ჩაიტვირთება;
# ამის შემდეგ notebook გაუშვი ზემოდან ხელახლა.
import importlib.util
import subprocess
import sys

if 'google.colab' in sys.modules and importlib.util.find_spec('qgis') is None:
    subprocess.run([sys.executable, '-m', 'pip', 'install', '-q', '--pre', 'condacolab'], check=True)
    import condacolab
    condacolab.install(dependencies={'qgis': '3.44.*', 'geemap': '*', 'ipyleaflet': '*', 'matplotlib': '*'})
''')

code(r'''
import os
import sys
import csv
import io
import base64
import zipfile
import urllib.request
from pathlib import Path

from qgis.core import QgsApplication

if QgsApplication.instance() is None:
    os.environ['QT_QPA_PLATFORM'] = 'offscreen'
    qgs = QgsApplication([], False)
    qgs.initQgis()

sys.path.append(os.path.join(QgsApplication.pkgDataPath(), 'python', 'plugins'))
import processing
from processing.core.Processing import Processing
Processing.initialize()

from qgis.core import (
    Qgis, QgsRasterLayer, QgsVectorLayer, QgsProject, QgsGeometry,
    QgsCoordinateReferenceSystem, QgsCoordinateTransform, QgsMapSettings,
    QgsMapRendererParallelJob, QgsColorRampShader, QgsRasterShader,
    QgsSingleBandPseudoColorRenderer, QgsPalettedRasterRenderer,
)
from qgis.PyQt.QtCore import QSize, QBuffer, QByteArray, QIODevice
from qgis.PyQt.QtGui import QColor
from osgeo import gdal
import numpy as np
import matplotlib.pyplot as plt

gdal.UseExceptions()
print('QGIS', Qgis.QGIS_VERSION)
''')

md(r'''
## მონაცემები

ვიყენებთ [X თემის](dem_slope_aspect_leafmap.ipynb) ფაილს: საქართველოს DEM 250 მ უჯრედით (**NASA SRTM**, საჯარო საკუთრება), რეგიონები და მუნიციპალიტეტები (OpenStreetMap, ODbL). კოორდინატთა სისტემა UTM 38N (EPSG:32638), ამიტომ ფართობები მეტრებში ითვლება.
''')

code(r'''
URL = 'https://osdoc.qgis.ge/Programming/PyQGIS/sample_data/topic_09/topic09_data.zip'
DATA = Path.home() / 'qgis_topic11'
DATA.mkdir(exist_ok=True)

if not (DATA / 'dem_georgia_250m.tif').exists():
    archive = DATA / 'topic09_data.zip'
    local = Path('../../sample_data/topic_09') / archive.name
    if local.exists():      # რეპოზიტორიის ასლში (მაგ. Binder) ფაილი უკვე გვაქვს
        import shutil
        shutil.copy(local, archive)
    else:
        urllib.request.urlretrieve(URL, archive)
    with zipfile.ZipFile(archive) as z:
        z.extractall(DATA)

def raster(path, name):
    layer = QgsRasterLayer(str(path), name)
    assert layer.isValid(), path
    return layer

dem = raster(DATA / 'dem_georgia_250m.tif', 'dem')
cell_area = dem.rasterUnitsPerPixelX() * dem.rasterUnitsPerPixelY() / 1e6     # კმ²
print(f'{dem.width()} × {dem.height()} უჯრედი, ბენდი: {dem.bandCount()}, '
      f'უჯრედის ფართობი {cell_area:.4f} კმ², {dem.crs().authid()}')
''')

md(r'''
## 1. ბენდის სტატისტიკა

`bandStatistics()` ერთ გამოძახებით ითვლის ძირითად მაჩვენებლებს. `NoData` უჯრედები (ქვეყნის საზღვრებს გარეთ) გამოთვლაში არ მონაწილეობს.
''')

code(r'''
s = dem.dataProvider().bandStatistics(1, Qgis.RasterBandStatistic.All)

print(f'უჯრედები       : {s.elementCount:,}')
print(f'მინიმუმი       : {s.minimumValue:,.0f} მ')
print(f'მაქსიმუმი      : {s.maximumValue:,.0f} მ')
print(f'საშუალო        : {s.mean:,.0f} მ')
print(f'სტანდ. გადახრა : {s.stdDev:,.0f} მ')
print(f'ფართობი        : {s.elementCount * cell_area:,.0f} კმ²')
''')

md(r'''
იგივე **Processing** ალგორითმით, HTML ანგარიშითა და ლექსიკონით:
''')

code(r'''
report = processing.run('native:rasterlayerstatistics', {
    'INPUT': dem, 'BAND': 1, 'OUTPUT_HTML_FILE': str(DATA / 'dem_stats.html')})
for key in ('MIN', 'MAX', 'MEAN', 'STD_DEV', 'RANGE'):
    print(f'{key:8}{report[key]:12,.1f}')
''')

md(r'''
## 2. მედიანა და კვანტილები (NumPy)

QGIS-ის ბენდის სტატისტიკა მედიანას არ იძლევა. რასტრს მასივად ვკითხულობთ და NumPy-ით ვთვლით. **NoData აუცილებლად უნდა ამოვაგდოთ**, თორემ შედეგი აზრს კარგავს.
''')

code(r'''
def read_values(path):
    ds = gdal.Open(str(path))
    band = ds.GetRasterBand(1)
    array = band.ReadAsArray()
    return array[array != band.GetNoDataValue()]

values = read_values(DATA / 'dem_georgia_250m.tif')
raw = gdal.Open(str(DATA / 'dem_georgia_250m.tif')).ReadAsArray()

print(f'საშუალო NoData-ს გარეშე : {values.mean():8,.0f} მ')
print(f'საშუალო NoData-თი      : {raw.mean():8,.0f} მ   ← არასწორი')
print(f'მედიანა                : {np.median(values):8,.0f} მ')
for q in (10, 25, 75, 90):
    print(f'{q:>2}-პროცენტილი         : {np.percentile(values, q):8,.0f} მ')
''')

md(r'''
საშუალო მედიანაზე მეტია: მაღალმთიანი უჯრედები განაწილებას მარჯვნივ „წელავს“.

## 3. ჰისტოგრამა
''')

code(r'''
def show_figure(fig, filename):
    path = DATA / filename
    fig.savefig(path, dpi=110, bbox_inches='tight')
    plt.close(fig)
    try:
        get_ipython()
    except NameError:                      # QGIS-ის Notebook plugin ან კონსოლი
        import webbrowser
        webbrowser.open(path.as_uri())
        print('გრაფიკი შენახულია:', path)
    else:
        from IPython.display import Image, display
        display(Image(filename=str(path)))

fig, ax = plt.subplots(figsize=(9, 4))
ax.hist(values, bins=np.arange(0, values.max() + 200, 200), color='#8c6d5a', edgecolor='white')
for value, label, color in ((values.mean(), 'mean', '#d7191c'), (np.median(values), 'median', '#2b83ba')):
    ax.axvline(value, color=color, linewidth=2, label=f'{label}: {value:,.0f} m')
ax.set_xlabel('elevation, m')
ax.set_ylabel('cells')
ax.set_title('Elevation distribution, Georgia')
ax.legend()
show_figure(fig, 'histogram.png')
''')

md(r'''
## 4. სიმაღლებრივი სარტყლები

უწყვეტ სიმაღლეს კლასებად ვყოფთ (`native:reclassifybytable`) და თითო კლასის ფართობს ვითვლით.
''')

code(r'''
BELTS = {1: '< 500 მ', 2: '500–1000 მ', 3: '1000–2000 მ', 4: '2000–3000 მ', 5: '≥ 3000 მ'}
BELT_COLORS = ['#1a9641', '#a6d96a', '#fee08b', '#d9a066', '#8c510a']

processing.run('native:reclassifybytable', {
    'INPUT_RASTER': dem, 'RASTER_BAND': 1,
    'TABLE': [-100, 500, 1, 500, 1000, 2, 1000, 2000, 3, 2000, 3000, 4, 3000, 6000, 5],
    'RANGE_BOUNDARIES': 1,                  # min <= value < max
    'NO_DATA': 0, 'DATA_TYPE': 1, 'OUTPUT': str(DATA / 'belts.tif')})
belts = raster(DATA / 'belts.tif', 'belts')

table = processing.run('native:rasterlayeruniquevaluesreport', {
    'INPUT': belts, 'BAND': 1, 'OUTPUT_TABLE': 'memory:'})['OUTPUT_TABLE']
areas = {int(f['value']): f['m2'] / 1e6 for f in table.getFeatures()}
total = sum(areas.values())
for value, label in BELTS.items():
    print(f'{label:14}{areas[value]:10,.0f} კმ²{areas[value] / total:8.1%}')
''')

code(r'''
fig, ax = plt.subplots(figsize=(9, 3.5))
labels = ['<500', '500-1000', '1000-2000', '2000-3000', '3000+']
ax.bar(labels, [areas[v] / total * 100 for v in BELTS], color=BELT_COLORS)
ax.set_xlabel('elevation belt, m')
ax.set_ylabel('% of territory')
show_figure(fig, 'belts.png')
''')

md(r'''
## 5. ზონალური სტატისტიკა რეგიონებად

`native:zonalstatisticsfb` თითო პოლიგონის ქვეშ მოხვედრილ უჯრედებს აჯამებს. `STATISTICS` კოდები: `0` რაოდენობა, `2` საშუალო, `3` მედიანა, `4` სტანდარტული გადახრა, `5` მინიმუმი, `6` მაქსიმუმი.

სასიმაღლო მონაცემი მთელ ქვეყანაზე გვაქვს, ამიტომ აფხაზეთი და შიდა ქართლი სხვა რეგიონების თანაბრად ითვლება.
''')

code(r'''
def vector(name):
    layer = QgsVectorLayer(f"{DATA / 'topic06.gpkg'}|layername={name}", name, 'ogr')
    assert layer.isValid(), name
    return processing.run('native:reprojectlayer', {
        'INPUT': layer, 'TARGET_CRS': 'EPSG:32638', 'OUTPUT': 'memory:'})['OUTPUT']

def zonal(polygons):
    return processing.run('native:zonalstatisticsfb', {
        'INPUT': polygons, 'INPUT_RASTER': dem, 'RASTER_BAND': 1, 'COLUMN_PREFIX': 'z_',
        'STATISTICS': [0, 2, 3, 4, 5, 6], 'OUTPUT': 'memory:'})['OUTPUT']

regions = zonal(vector('regions'))
region_rows = sorted(({'name': f['name'], 'area_km2': f['z_count'] * cell_area,
                       'min': f['z_min'], 'median': f['z_median'], 'mean': f['z_mean'],
                       'max': f['z_max'], 'std': f['z_stdev']} for f in regions.getFeatures()),
                     key=lambda r: -r['mean'])

print(f"{'რეგიონი':34}{'კმ²':>8}{'მინ':>7}{'მედიანა':>9}{'საშ.':>7}{'მაქს':>7}{'σ':>6}")
for r in region_rows:
    print(f"{r['name']:34}{r['area_km2']:>8,.0f}{r['min']:>7,.0f}{r['median']:>9,.0f}"
          f"{r['mean']:>7,.0f}{r['max']:>7,.0f}{r['std']:>6,.0f}")
''')

md(r'''
### მუნიციპალიტეტები: სიმაღლის ამპლიტუდა

ამპლიტუდა (მაქს − მინ) აჩვენებს, რამდენად დანაწევრებულია რელიეფი ერთ მუნიციპალიტეტში.
''')

code(r'''
municipalities = zonal(vector('municipalities'))
ranked = sorted(municipalities.getFeatures(), key=lambda f: f['z_max'] - f['z_min'])

print('ყველაზე დანაწევრებული:')
for f in ranked[:-6:-1]:
    print(f"  {f['name']:32}{f['z_max'] - f['z_min']:>7,.0f} მ")
print('ყველაზე ბრტყელი:')
for f in ranked[:5]:
    print(f"  {f['name']:32}{f['z_max'] - f['z_min']:>7,.0f} მ")
''')

md(r'''
## 6. geemap რუკა

რასტრს ჯერ QGIS-ის სიმბოლიზებით ვხატავთ სურათად ვებრუკების სისტემაში (EPSG:3857) და მას `ImageOverlay`-ით ვადებთ რუკას.

საბაზო რუკად ვიყენებთ **წარწერების გარეშე** რელიეფს (Esri World Shaded Relief), საზღვრებსა და სახელებს კი ჩვენი მონაცემებიდან ვიღებთ.
''')

code(r'''
import geemap
import ipyleaflet
import ipywidgets as widgets

WGS = QgsCoordinateReferenceSystem('EPSG:4326')
MERCATOR = QgsCoordinateReferenceSystem('EPSG:3857')
RELIEF = ('https://server.arcgisonline.com/ArcGIS/rest/services/World_Shaded_Relief/'
          'MapServer/tile/{z}/{y}/{x}')

def overlay(layer, name, width=1400, opacity=0.85):
    settings = QgsMapSettings()
    settings.setLayers([layer])
    settings.setDestinationCrs(MERCATOR)
    settings.setTransformContext(QgsProject.instance().transformContext())
    settings.setBackgroundColor(QColor(0, 0, 0, 0))
    extent = settings.layerExtentToOutputExtent(layer, layer.extent())
    settings.setOutputSize(QSize(width, round(width * extent.height() / extent.width())))
    settings.setExtent(extent)
    job = QgsMapRendererParallelJob(settings)
    job.start()
    job.waitForFinished()
    data = QByteArray()
    buffer = QBuffer(data)
    buffer.open(QIODevice.OpenModeFlag.WriteOnly)
    job.renderedImage().save(buffer, 'PNG')
    box = QgsCoordinateTransform(MERCATOR, WGS, QgsProject.instance()) \
        .transformBoundingBox(settings.visibleExtent())
    return ipyleaflet.ImageOverlay(
        url='data:image/png;base64,' + base64.b64encode(bytes(data)).decode(),
        bounds=((box.yMinimum(), box.xMinimum()), (box.yMaximum(), box.xMaximum())),
        opacity=opacity, name=name)

def geojson(layer, name, color_of=None, color='#222222'):
    to_wgs = QgsCoordinateTransform(layer.crs(), WGS, QgsProject.instance())
    features = []
    for f in layer.getFeatures():
        geom = QgsGeometry(f.geometry()).simplify(400)
        geom.transform(to_wgs)
        style = {'color': color, 'weight': 1.2, 'fillOpacity': 0}
        if color_of:
            style.update(fillColor=color_of(f), fillOpacity=0.85)
        features.append({'type': 'Feature', 'properties': {'style': style},
                         'geometry': json.loads(geom.asJson(5))})
    return ipyleaflet.GeoJSON(data={'type': 'FeatureCollection', 'features': features}, name=name)

def labels(layer, text_of):
    """წარწერები პოლიგონის შიგნით."""
    to_wgs = QgsCoordinateTransform(layer.crs(), WGS, QgsProject.instance())
    group = ipyleaflet.LayerGroup(name='წარწერები')
    for f in layer.getFeatures():
        point = f.geometry().pointOnSurface()
        point.transform(to_wgs)
        p = point.asPoint()
        # ნულოვანი ზომის ხატულა: DivIcon-ის თეთრი ჩარჩო არ ჩანს, ტექსტი ცენტრდება
        html = ('<div style="position:absolute;transform:translate(-50%,-50%);white-space:nowrap;'
                'font:bold 10px/1.15 sans-serif;text-align:center;'
                f'text-shadow:0 0 3px white,0 0 3px white,0 0 3px white">{text_of(f)}</div>')
        group.add(ipyleaflet.Marker(location=(p.y(), p.x()), draggable=False, icon=ipyleaflet.DivIcon(
            html=html, icon_size=[0, 0], icon_anchor=[0, 0], bg_pos=[0, 0])))
    return group

def legend(m, title, items):
    rows = ''.join(f'<div><span style="display:inline-block;width:14px;height:14px;'
                   f'background:{c};margin-right:6px"></span>{t}</div>' for c, t in items)
    m.add(ipyleaflet.WidgetControl(position='bottomleft', widget=widgets.HTML(
        f'<div style="background:white;padding:6px 10px;font:13px sans-serif"><b>{title}</b>{rows}</div>')))

def new_map():
    m = geemap.Map(ee_initialize=False, center=(42.15, 43.5), zoom=7, height='540px',
                   basemap=ipyleaflet.TileLayer(url=RELIEF, name='რელიეფი (Esri)',
                                                attribution='Tiles © Esri'),
                   draw_ctrl=False, measure_ctrl=False, search_ctrl=False,
                   toolbar_ctrl=False, data_ctrl=False)
    return m

def show_map(m, filename):
    try:
        get_ipython()
    except NameError:                      # QGIS-ის Notebook plugin ან კონსოლი
        import webbrowser
        path = DATA / filename
        m.to_html(str(path), title=filename)
        webbrowser.open(path.as_uri())
        print('რუკა შენახულია:', path)
    else:
        from IPython.display import display
        display(m)
''')

md(r'''
### რუკა 1: სიმაღლებრივი სარტყლები
''')

code(r'''
import json

classes = [QgsPalettedRasterRenderer.Class(v, QColor(c), BELTS[v]) for v, c in zip(BELTS, BELT_COLORS)]
belts.setRenderer(QgsPalettedRasterRenderer(belts.dataProvider(), 1, classes))

m = new_map()
m.add(overlay(belts, 'სარტყლები'))
m.add(geojson(vector('regions'), 'რეგიონები'))
legend(m, 'სიმაღლე', list(zip(BELT_COLORS, BELTS.values())))
show_map(m, 'belts.html')
''')

md(r'''
### რუკა 2: რეგიონის საშუალო სიმაღლე
''')

code(r'''
BREAKS = [800, 1200, 1600, 2000]
PALETTE = ['#ffffd4', '#fed98e', '#fe9929', '#d95f0e', '#993404']

m = new_map()
m.add(geojson(regions, 'საშუალო სიმაღლე',
              color_of=lambda f: PALETTE[sum(f['z_mean'] >= b for b in BREAKS)], color='#444444'))

def short(name):
    for long, brief in ((' ავტონომიური რესპუბლიკა', ' ა/რ'), ('-ზემო ', '-<br>ზემო '), (' და ', ' და<br>'), ('-მთიანეთი', '-<br>მთიანეთი')):
        name = name.replace(long, brief)
    return name

m.add(labels(regions, lambda f: f"{short(f['name'])}<br>{f['z_mean']:,.0f} მ"))
legend(m, 'საშუალო სიმაღლე', list(zip(PALETTE, ['< 800 მ', '800–1200 მ', '1200–1600 მ',
                                                '1600–2000 მ', '≥ 2000 მ'])))
show_map(m, 'regions.html')
''')

md(r'''
## 7. ავტომატიზაცია: ანგარიში CSV-ში

`utf-8-sig` კოდირებით Excel ქართულ ასოებს სწორად ხსნის.
''')

code(r'''
def write_csv(rows, path):
    with open(path, 'w', newline='', encoding='utf-8-sig') as f:
        writer = csv.DictWriter(f, fieldnames=rows[0].keys())
        writer.writeheader()
        writer.writerows({k: round(v, 1) if isinstance(v, float) else v for k, v in r.items()}
                         for r in rows)
    print(f'{path.name}: {len(rows)} სტრიქონი')

write_csv(region_rows, DATA / 'region_statistics.csv')
''')

md(r'''
## სავარჯიშოები

**სავალდებულო (სილაბუსის დავალება):** დათვალე რასტრული მონაცემის სტატისტიკა და აჩვენე `geemap`-ით.

1. იგივე სტატისტიკა დათვალე `dem_kazbegi_30m.tif`-ზე და შეადარე ქვეყნის მაჩვენებლებს.
2. დაამატე სარტყელი 0 მ-ზე ქვემოთ. სად არის ასეთი უჯრედები?
3. ააგე დახრილობის რასტრი (`gdal:slope`) და მისი ზონალური სტატისტიკა რეგიონებად.
4. მუნიციპალიტეტების ამპლიტუდა აჩვენე რუკაზე `geojson()` ფუნქციით.
5. CSV-ს დაამატე თითო რეგიონის 90-ე პროცენტილი (`native:zonalstatisticsfb`-ს იგი არ აქვს: გამოიყენე `gdal.Warp` კონტურით და NumPy).

## თვითშემოწმება

<details>
<summary>რატომ უნდა გამოვრიცხოთ NoData სტატისტიკიდან?</summary>

NoData ხელოვნური რიცხვია (აქ -32768). თუ გამოთვლაში მოხვდა, საშუალო, მინიმუმი და გადახრა სრულიად არასწორი გამოვა.

</details>

<details>
<summary>როდის არის მედიანა საშუალოზე უკეთესი მაჩვენებელი?</summary>

როცა განაწილება ასიმეტრიულია: რამდენიმე ძალიან მაღალი მნიშვნელობა საშუალოს წევს, მედიანას კი თითქმის არ ცვლის.

</details>

<details>
<summary>რას აკეთებს ზონალური სტატისტიკა?</summary>

თითო პოლიგონისთვის ითვლის მის შიგნით მოხვედრილი რასტრის უჯრედების სტატისტიკას და ატრიბუტებში წერს.

</details>

<details>
<summary>რატომ ვითვლით ფართობს მეტრულ პროექციაში?</summary>

გეოგრაფიულ კოორდინატებში უჯრედის ფართობი გრადუსებშია და განედის მიხედვით იცვლება.

</details>
''')


def lines(text):
    return text.splitlines(keepends=True)


cells = []
for i, (kind, source) in enumerate(CELLS):
    cell = {'cell_type': kind, 'id': f'cell{i:02d}', 'metadata': {}, 'source': lines(source)}
    if kind == 'code':
        cell.update(execution_count=None, outputs=[])
    cells.append(cell)

nb = {'cells': cells, 'nbformat': 4, 'nbformat_minor': 5,
      'metadata': {'kernelspec': {'name': 'python3', 'display_name': 'Python 3', 'language': 'python'},
                   'language_info': {'name': 'python'}}}
path = os.path.join(os.path.dirname(os.path.abspath(__file__)), '..', 'docs', 'Programming', 'PyQGIS',
                    'PyQGIS_topics', 'jupyter', 'raster_statistics_geemap.ipynb')
with open(path, 'w', encoding='utf-8') as fh:
    json.dump(nb, fh, ensure_ascii=False, indent=1)
    fh.write('\n')
print(len(cells), 'cells ->', os.path.normpath(path))
