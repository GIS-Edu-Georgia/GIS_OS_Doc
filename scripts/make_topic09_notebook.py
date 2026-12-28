"""მე-9 თემის notebook-ის აწყობა (უჯრები აქ რედაქტირდება).

გაშვება:  python3 scripts/make_topic09_notebook.py
შედეგებიანი ვერსიისთვის შემდეგ (QGIS + jupyterlab + leafmap გარემოში):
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
# ციფრული სასიმაღლო მოდელი, დახრილობა და ექსპოზიცია PyQGIS-ით, ვიზუალიზაცია leafmap-ით

**თემა X** · გეოსაინფორმაციო სისტემების პროგრამირება

კითხვები, რომლებსაც ამ notebook-ში ვპასუხობთ (ყაზბეგის რაიონი და მთელი საქართველო):

1. როგორ მივიღოთ **იზოხაზები** სასიმაღლო მოდელიდან და როგორ ავაგოთ იზოხაზებიდან ისევ **DEM**?
2. რამდენად ზუსტია ასე მიღებული მოდელი და როგორ მოქმედებს იზოხაზების ბიჯი?
3. სად არის ციცაბო ფერდობები და საით არის ისინი მიმართული?
4. რომელი მუნიციპალიტეტია ყველაზე მთიანი და რა კავშირშია ეს მოსახლეობის სიმჭიდროვესთან?

```mermaid
flowchart LR
    A[SRTM DEM] -->|gdal:contour| B[იზოხაზები]
    B -->|TIN ინტერპოლაცია| C[DEM]
    C --> D[დახრილობა]
    C --> E[ექსპოზიცია]
    D --> F[კლასები და ფართობები]
    E --> F
    F --> G[leafmap რუკა]
```

| ცნება | რას ნიშნავს |
|---|---|
| **DEM** | რასტრი, რომლის თითო უჯრედის მნიშვნელობა სიმაღლეა |
| **იზოხაზი** | ტოლი სიმაღლის წერტილების შემაერთებელი ხაზი |
| **დახრილობა (Slope)** | ზედაპირის დაქანება გრადუსებში (0 = ბრტყელი) |
| **ექსპოზიცია (Aspect)** | საით არის ფერდობი მიმართული: 0° ჩრდილოეთი, 90° აღმოსავლეთი, 180° სამხრეთი |
''')

md(r'''
## მონაცემების წყაროები

| მონაცემი | წყარო | ბმული |
|---|---|---|
| სიმაღლეები (DEM) | NASA SRTM, 1 arc-second (SRTMGL1), საჯარო საკუთრება | [NASA Earthdata](https://www.earthdata.nasa.gov/data/catalog/lpcloud-srtmgl1-003), [DOI](https://doi.org/10.5067/MEASURES/SRTM/SRTMGL1.003) |
| რეგიონების და მუნიციპალიტეტების საზღვრები | © OpenStreetMap contributors ([ODbL](https://www.openstreetmap.org/copyright)), 2026-10-13-ის ამონაწერი | [Geofabrik: Georgia](https://download.geofabrik.de/europe/georgia.html) |
| მოსახლეობა (მუნიციპალიტეტები, რეგიონები) | **პირველწყარო: საქართველოს სტატისტიკის ეროვნული სამსახური (საქსტატი)**, 2024 წლის მოსახლეობის აღწერა (14.11.2024) | [ცხრილი (XLSX)](https://www.geostat.ge/media/80611/2.-Population-of-Georgia-by-self-governed-units,-urban-rural-settlements-and-sex.xlsx), [აღწერის საბოლოო შედეგები (PDF)](https://www.geostat.ge/media/78282/2024-Population-and-Agricultural-Census-of-Georgia-Finalized-results.pdf) |
| საბაზო რუკა | OpenStreetMap-ის ფილები (მხოლოდ ფონი) | [openstreetmap.org](https://www.openstreetmap.org/) |

საზღვრები დამუშავებულია სასწავლოდ: აფხაზეთი და შიდა ქართლი საქართველოს ტერიტორიის შემადგენელი ნაწილებია.

**დოკუმენტაცია:** [leafmap](https://leafmap.org), [PyQGIS Developer Cookbook](https://docs.qgis.org/latest/en/docs/pyqgis_developer_cookbook/), [Processing ალგორითმები](https://docs.qgis.org/latest/en/docs/user_manual/processing_algs/).

**ინსტალაცია:** [Jupyter Notebook-ისა და QGIS plugin-ის დაყენება](installation.md).
''')

md(r'''
## გარემოს მომზადება

### ა) ცალკე JupyterLab (რეკომენდებულია)

```bash
python3 -m venv --system-site-packages ~/qgis-jupyter
~/qgis-jupyter/bin/pip install jupyterlab leafmap folium "numpy<2"
~/qgis-jupyter/bin/jupyter lab
```

`"numpy<2"` საჭიროა, თუ სისტემის QGIS NumPy 1.x-ით არის აგებული: ახალი NumPy მის რასტრულ ხელსაწყოებს აფუჭებს. Windows-ზე გახსენი **OSGeo4W Shell** და გაუშვი `python -m pip install jupyterlab leafmap folium`.

### ბ) QGIS-ის Notebook plugin

`Plugins → Manage and Install Plugins → Notebook` (OpenGeos). leafmap QGIS-ის Python-ში უნდა იყოს დაყენებული. plugin რუკას ვერ აჩვენებს, ამიტომ `show_map()` HTML ფაილს ბრაუზერში ხსნის.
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
    condacolab.install(dependencies={'qgis': '3.44.*', 'leafmap': '*', 'folium': '*'})
''')

code(r'''
import os
import sys
import csv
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
    Qgis, QgsRasterLayer, QgsVectorLayer, QgsProject,
    QgsCoordinateReferenceSystem, QgsCoordinateTransform, QgsMapSettings,
    QgsMapRendererParallelJob, QgsColorRampShader, QgsRasterShader,
    QgsSingleBandPseudoColorRenderer, QgsPalettedRasterRenderer, QgsFeatureRequest, NULL,
)
from qgis.PyQt.QtCore import QSize
from qgis.PyQt.QtGui import QColor

print('QGIS', Qgis.QGIS_VERSION)
''')

md(r'''
## მონაცემები

| ფაილი | შინაარსი |
|---|---|
| `dem_kazbegi_30m.tif` | 18 × 18 კმ ყაზბეგთან, უჯრედი 30 მ |
| `dem_georgia_250m.tif` | მთელი საქართველო, უჯრედი 250 მ (საშუალო სიმაღლე) |
| `topic06.gpkg` | მუნიციპალიტეტები, რეგიონები და ტერიტორია მონაცემის გარეშე (OSM) |
| `geostat_population_2024.csv` | მოსახლეობა (საქსტატი, 2024) |

სიმაღლეები: **NASA SRTM** (1 arc-second), საჯარო საკუთრება. კოორდინატთა სისტემა: UTM 38N (EPSG:32638).
''')

code(r'''
URL = 'https://osdoc.qgis.ge/Programming/PyQGIS/sample_data/topic_09/topic09_data.zip'
DATA = Path.home() / 'qgis_topic09'
DATA.mkdir(exist_ok=True)

if not (DATA / 'dem_kazbegi_30m.tif').exists():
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

def stats(layer):
    return layer.dataProvider().bandStatistics(1, Qgis.RasterBandStatistic.All)

dem = raster(DATA / 'dem_kazbegi_30m.tif', 'dem')
s = stats(dem)
print(f'ზომა: {dem.width()} × {dem.height()} უჯრედი, უჯრედი {dem.rasterUnitsPerPixelX():.0f} მ')
print(f'სიმაღლე: {s.minimumValue:.0f} – {s.maximumValue:.0f} მ, საშუალო {s.mean:.0f} მ')
''')

md(r'''
## leafmap: რასტრის ჩვენება რუკაზე

leafmap Python-ის რუკების ბიბლიოთეკაა. აქ მისი **folium** ვარიანტი გამოგვაქვს: რუკა ჩვეულებრივი HTML-ია და ვებგვერდზეც ჩანს.

რასტრს ასე ვაჩვენებთ:

1. QGIS-ის სიმბოლიზებით (ფერები) ვხატავთ სურათად **Web Mercator**-ში (EPSG:3857), ვებრუკების სისტემაში;
2. სურათს რუკაზე მის საზღვრებში ვადებთ (`ImageOverlay`).
''')

code(r'''
import folium
import leafmap.foliumap as leafmap

WGS = QgsCoordinateReferenceSystem('EPSG:4326')
MERCATOR = QgsCoordinateReferenceSystem('EPSG:3857')

def pseudocolor(layer, stops, discrete=False):
    """stops: [(მნიშვნელობა, ფერი, წარწერა)]; discrete=True — მკვეთრი კლასები."""
    ramp = QgsColorRampShader(stops[0][0], stops[-1][0])
    ramp.setColorRampType(Qgis.ShaderInterpolationMethod.Discrete if discrete
                          else Qgis.ShaderInterpolationMethod.Linear)
    ramp.setColorRampItemList([QgsColorRampShader.ColorRampItem(v, QColor(c), t) for v, c, t in stops])
    shader = QgsRasterShader()
    shader.setRasterShaderFunction(ramp)
    layer.setRenderer(QgsSingleBandPseudoColorRenderer(layer.dataProvider(), 1, shader))
    return layer

def to_image(layer, filename, width=900):
    """ხატავს შრეს PNG-ად და აბრუნებს (გზა, [[სამხრეთი, დასავლეთი], [ჩრდილოეთი, აღმოსავლეთი]])."""
    settings = QgsMapSettings()
    settings.setLayers([layer])
    settings.setDestinationCrs(MERCATOR)
    settings.setTransformContext(QgsProject.instance().transformContext())
    settings.setBackgroundColor(QColor(0, 0, 0, 0))          # ფონი გამჭვირვალე
    extent = settings.layerExtentToOutputExtent(layer, layer.extent())
    settings.setOutputSize(QSize(width, round(width * extent.height() / extent.width())))
    settings.setExtent(extent)
    job = QgsMapRendererParallelJob(settings)
    job.start()
    job.waitForFinished()
    path = DATA / filename
    job.renderedImage().save(str(path))
    to_wgs = QgsCoordinateTransform(MERCATOR, WGS, QgsProject.instance())
    box = to_wgs.transformBoundingBox(settings.visibleExtent())
    return path, [[box.yMinimum(), box.xMinimum()], [box.yMaximum(), box.xMaximum()]]

def add_raster(m, layer, name, opacity=0.8, width=900, show=True):
    path, bounds = to_image(layer, f'{name}.png'.replace(' ', '_'), width)
    folium.raster_layers.ImageOverlay(str(path), bounds=bounds, name=name,
                                      opacity=opacity, show=show).add_to(m)
    return bounds

def legend(m, title, items, side='left'):
    """items: [(ფერი, წარწერა)]"""
    rows = ''.join(f'<div><span style="display:inline-block;width:14px;height:14px;'
                   f'background:{c};margin-right:6px"></span>{t}</div>' for c, t in items)
    m.get_root().html.add_child(folium.Element(
        f'<div style="position:absolute;bottom:84px;{side}:12px;z-index:1000;background:white;'
        f'padding:8px 10px;border-radius:6px;font:13px sans-serif"><b>{title}</b>{rows}</div>'))

def new_map(center=(42.68, 44.57), zoom=12):
    return leafmap.Map(center=center, zoom=zoom, height=540, draw_control=False,
                       measure_control=False, search_control=False, layers_control=False)

def show_map(m, filename='map.html'):
    folium.LayerControl(collapsed=False).add_to(m)
    try:
        get_ipython()                      # მხოლოდ Jupyter-ში არსებობს
    except NameError:                      # QGIS-ის Notebook plugin ან კონსოლი
        import webbrowser
        path = DATA / filename
        m.save(str(path))
        webbrowser.open(path.as_uri())
        print('რუკა შენახულია:', path)
    else:
        from IPython.display import display
        display(m)

ELEVATION = [(1300, '#1a9641', '1300 მ'), (2000, '#a6d96a', '2000 მ'), (2700, '#ffffbf', '2700 მ'),
             (3400, '#d9a066', '3400 მ'), (4200, '#8c6d5a', '4200 მ'), (5000, '#ffffff', '5000 მ')]
''')

md(r'''
## 1. იზოხაზები DEM-იდან

`gdal:contour`: `INTERVAL` იზოხაზებს შორის სიმაღლის ბიჯია, `FIELD_NAME` კი ველი, რომელშიც სიმაღლე ჩაიწერება.
''')

code(r'''
def contour(dem_layer, interval, output):
    result = processing.run('gdal:contour', {
        'INPUT': dem_layer, 'BAND': 1, 'INTERVAL': interval, 'FIELD_NAME': 'ELEV',
        'OUTPUT': str(output)})
    layer = QgsVectorLayer(result['OUTPUT'], f'contour_{interval}', 'ogr')
    assert layer.isValid()
    return layer

iso = contour(dem, 100, DATA / 'contour_100.gpkg')
levels = sorted({f['ELEV'] for f in iso.getFeatures()})
print(f'ხაზი: {iso.featureCount()}, დონე: {len(levels)} ({levels[0]:.0f} – {levels[-1]:.0f} მ)')
''')

md(r'''
## 2. DEM იზოხაზებიდან (TIN ინტერპოლაცია)

ეს სილაბუსის დავალების ძირითადი ნაბიჯია. **TIN** იზოხაზების წვეროებს სამკუთხედებით აერთებს და თითო უჯრედის სიმაღლეს სამკუთხედის სიბრტყიდან იღებს.

`INTERPOLATION_DATA` სტრიქონია: `შრე::~::0::~::ველის ნომერი::~::1`. ბოლო `1` ნიშნავს, რომ შრე სტრუქტურული ხაზებია.
''')

code(r'''
def dem_from_contours(contours, output, cell=30):
    field = contours.fields().indexOf('ELEV')
    e = dem.extent()
    processing.run('qgis:tininterpolation', {
        'INTERPOLATION_DATA': f'{contours.source()}::~::0::~::{field}::~::1',
        'METHOD': 0,
        'EXTENT': f'{e.xMinimum()},{e.xMaximum()},{e.yMinimum()},{e.yMaximum()} [EPSG:32638]',
        'PIXEL_SIZE': cell,
        'OUTPUT': str(output)})
    return raster(output, output.stem)

dem_tin = dem_from_contours(iso, DATA / 'dem_from_contours_100.tif')
s = stats(dem_tin)
print(f'ზომა: {dem_tin.width()} × {dem_tin.height()}, სიმაღლე {s.minimumValue:.0f} – {s.maximumValue:.0f} მ')
''')

md(r'''
### რამდენად ზუსტია? ბიჯის გავლენა

აგებულ მოდელს საწყის SRTM-ს ვაკლებთ. `gdal:rastercalculator`-ში `abs(A-B)` თითო უჯრედის შეცდომაა.
''')

code(r'''
def error_stats(model, label):
    out = DATA / f'error_{label}.tif'
    processing.run('gdal:rastercalculator', {
        'INPUT_A': dem, 'BAND_A': 1, 'INPUT_B': model, 'BAND_B': 1,
        'FORMULA': 'abs(A.astype(float)-B)', 'NO_DATA': -9999, 'RTYPE': 5,
        'EXTENT_OPT': 3, 'OUTPUT': str(out)})          # 3 = საერთო ფართობი
    return stats(raster(out, label))

print(f"{'ბიჯი':>6}{'ხაზი':>8}{'საშ. შეცდომა':>16}{'მაქს. შეცდომა':>16}")
for interval in (50, 100, 250):
    lines = contour(dem, interval, DATA / f'contour_{interval}_t.gpkg')
    model = dem_from_contours(lines, DATA / f'dem_tin_{interval}.tif')
    e = error_stats(model, f'tin{interval}')
    print(f'{interval:>5}მ{lines.featureCount():>8}{e.mean:>14.1f} მ{e.maximumValue:>14.0f} მ')
''')

md(r'''
უფრო ხშირი იზოხაზები ზუსტ მოდელს იძლევა. მაქსიმალური შეცდომა ჩვეულებრივ მწვერვალებსა და ღრმა ხეობებშია, სადაც უკანასკნელ იზოხაზსა და რეალურ წერტილს შორის ინფორმაცია იკარგება.

### რუკა 1: სიმაღლე და იზოხაზები
''')

code(r'''
import json
from qgis.core import QgsGeometry

def add_contours(m, contours, name, every=500, show=True):
    """რუკაზე მხოლოდ მთავარ იზოხაზებს ვაჩვენებთ (ყოველ `every` მეტრში), გამარტივებულად."""
    to_wgs = QgsCoordinateTransform(contours.crs(), WGS, QgsProject.instance())
    features = []
    for f in contours.getFeatures():
        if f['ELEV'] % every or f.geometry().length() < 500:
            continue
        geom = QgsGeometry(f.geometry()).simplify(30)
        geom.transform(to_wgs)
        features.append({'type': 'Feature', 'properties': {'ELEV': f['ELEV']},
                         'geometry': json.loads(geom.asJson(5))})
    folium.GeoJson({'type': 'FeatureCollection', 'features': features}, name=name, show=show,
                   style_function=lambda ft: {'color': '#5a3d2b', 'weight': 1},
                   tooltip=folium.GeoJsonTooltip(fields=['ELEV'], aliases=['სიმაღლე, მ'])).add_to(m)

pseudocolor(dem, ELEVATION)
m = new_map()
add_raster(m, dem, 'სიმაღლე (SRTM)')
add_contours(m, iso, 'იზოხაზები, 500 მ')
legend(m, 'სიმაღლე', [(c, t) for _, c, t in ELEVATION])
show_map(m, 'elevation.html')
''')

md(r'''
## 3. დახრილობა და ექსპოზიცია

დავთვალოთ **იზოხაზებიდან აგებულ** მოდელზე (დავალების მიხედვით). `gdal:slope` გრადუსებში აბრუნებს დახრილობას, `gdal:aspect` კი მიმართულებას 0–360°; ბრტყელ უჯრედს `-9999` (მონაცემი არ არის) აქვს.
''')

code(r'''
def derive(algorithm, source, output, **params):
    processing.run(algorithm, {'INPUT': source, 'BAND': 1, 'OUTPUT': str(output), **params})
    return raster(output, output.stem)

slope = derive('gdal:slope', dem_tin, DATA / 'slope.tif', SCALE=1, AS_PERCENT=False)
aspect = derive('gdal:aspect', dem_tin, DATA / 'aspect.tif', TRIG_ANGLE=False, ZERO_FLAT=False)
hillshade = derive('gdal:hillshade', dem, DATA / 'hillshade.tif', Z_FACTOR=1, SCALE=1,
                   AZIMUTH=315, ALTITUDE=45)

for layer, title in ((slope, 'დახრილობა'), (aspect, 'ექსპოზიცია')):
    s = stats(layer)
    print(f'{title:12} მინ {s.minimumValue:6.1f}  მაქს {s.maximumValue:6.1f}  საშუალო {s.mean:6.1f}')
''')

md(r'''
## 4. კლასები და ფართობები

`native:reclassifybytable` უწყვეტ მნიშვნელობებს კლასებად აქცევს. `TABLE` სამეულებია: `[მინ, მაქს, ახალი მნიშვნელობა, ...]`.
''')

code(r'''
def reclassify(source, table, output):
    processing.run('native:reclassifybytable', {
        'INPUT_RASTER': source, 'RASTER_BAND': 1, 'TABLE': table,
        'RANGE_BOUNDARIES': 1,          # min <= value < max
        'NO_DATA': 0, 'DATA_TYPE': 1, 'OUTPUT': str(output)})
    return raster(output, output.stem)

def area_by_class(layer, labels):
    table = processing.run('native:rasterlayeruniquevaluesreport', {
        'INPUT': layer, 'BAND': 1, 'OUTPUT_TABLE': 'memory:'})['OUTPUT_TABLE']
    areas = {int(f['value']): f['m2'] / 1e6 for f in table.getFeatures()}
    total = sum(areas.values())
    for value, label in labels.items():
        km2 = areas.get(value, 0)
        print(f'  {label:26}{km2:8.1f} კმ²{km2 / total:8.1%}')

SLOPE_CLASSES = {1: '0–10° (ბრტყელი, სუსტი)', 2: '10–25° (საშუალო)', 3: '25–35° (ციცაბო)',
                 4: '35° და მეტი (ძალიან)'}
slope_classes = reclassify(slope, [0, 10, 1, 10, 25, 2, 25, 35, 3, 35, 91, 4], DATA / 'slope_classes.tif')
area_by_class(slope_classes, SLOPE_CLASSES)
''')

md(r'''
ექსპოზიციას ოთხ მხარედ ვყოფთ. ჩრდილოეთი ორ ინტერვალზეა გაყოფილი (315–360 და 0–45), ამიტომ ორივეს ერთი კოდი აქვს.
''')

code(r'''
ASPECT_CLASSES = {1: 'ჩრდილოეთი', 2: 'აღმოსავლეთი', 3: 'სამხრეთი', 4: 'დასავლეთი'}
aspect_classes = reclassify(aspect, [0, 45, 1, 45, 135, 2, 135, 225, 3, 225, 315, 4, 315, 361, 1],
                            DATA / 'aspect_classes.tif')
area_by_class(aspect_classes, ASPECT_CLASSES)
''')

md(r'''
ოთხი მხარის ჯამი დახრილობის კლასების ჯამზე ნაკლებია: ბრტყელ უჯრედს მიმართულება არ აქვს. TIN-ში ასეთი ადგილები ხშირად ხელოვნურია: თუ სამკუთხედის სამივე წვერო ერთ იზოხაზზეა, ის ჰორიზონტალური გამოდის (განსაკუთრებით მწვერვალებზე, ქედებსა და ხეობის ფსკერზე).
''')

md(r'''
### რუკა 2: დახრილობა და ექსპოზიცია

კლასიფიცირებულ რასტრს `QgsPalettedRasterRenderer` ფერავს: თითო მნიშვნელობა, თითო ფერი. მარჯვენა ზედა კუთხეში შრეები გადართე.
''')

code(r'''
def paletted(layer, labels, colors):
    classes = [QgsPalettedRasterRenderer.Class(v, QColor(c), labels[v]) for v, c in zip(labels, colors)]
    layer.setRenderer(QgsPalettedRasterRenderer(layer.dataProvider(), 1, classes))

SLOPE_COLORS = ['#1a9850', '#fee08b', '#f46d43', '#a50026']
ASPECT_COLORS = ['#2c7bb6', '#ffffbf', '#d7191c', '#1a9641']
paletted(slope_classes, SLOPE_CLASSES, SLOPE_COLORS)
paletted(aspect_classes, ASPECT_CLASSES, ASPECT_COLORS)

m = new_map()
add_raster(m, hillshade, 'რელიეფის ჩრდილი', opacity=1.0)
add_raster(m, slope_classes, 'დახრილობა', opacity=0.6)
add_raster(m, aspect_classes, 'ექსპოზიცია', opacity=0.6, show=False)
legend(m, 'დახრილობა', list(zip(SLOPE_COLORS, SLOPE_CLASSES.values())))
show_map(m, 'slope_aspect.html')
''')

md(r'''
## 5. მთელი საქართველო: მთიანობა და მოსახლეობა

250 მ-იან მოდელზე ვითვლით დახრილობას და `native:zonalstatisticsfb`-ით თითო მუნიციპალიტეტის საშუალო სიმაღლესა და დახრილობას.

> უხეში უჯრედი დახრილობას **ამცირებს**: 250 მ-იანი და 30 მ-იანი მოდელის გრადუსები ერთმანეთს არ შეადარო.
''')

code(r'''
dem_ge = raster(DATA / 'dem_georgia_250m.tif', 'georgia')
slope_ge = derive('gdal:slope', dem_ge, DATA / 'slope_georgia.tif', SCALE=1, AS_PERCENT=False)

def vector(name):
    layer = QgsVectorLayer(f"{DATA / 'topic06.gpkg'}|layername={name}", name, 'ogr')
    assert layer.isValid(), name
    return processing.run('native:reprojectlayer', {
        'INPUT': layer, 'TARGET_CRS': 'EPSG:32638', 'OUTPUT': 'memory:'})['OUTPUT']

def zonal(polygons, source, prefix):
    return processing.run('native:zonalstatisticsfb', {
        'INPUT': polygons, 'INPUT_RASTER': source, 'RASTER_BAND': 1,
        'COLUMN_PREFIX': prefix, 'STATISTICS': [2],           # 2 = საშუალო
        'OUTPUT': 'memory:'})['OUTPUT']

municipalities = zonal(zonal(vector('municipalities'), dem_ge, 'elev_'), slope_ge, 'slope_')

with open(DATA / 'geostat_population_2024.csv', encoding='utf-8') as f:
    population = {r['name']: int(r['total']) for r in csv.DictReader(f)}

rows = [(f['name'], f['elev_mean'], f['slope_mean'],
         population[f['name']] / (f.geometry().area() / 1e6)) for f in municipalities.getFeatures()]

print(f"{'ყველაზე მთიანი':30}{'სიმაღლე':>9}{'დახრა':>8}{'კაცი/კმ²':>10}")
for name, elevation, slope_mean, density in sorted(rows, key=lambda r: -r[2])[:8]:
    print(f'{name:30}{elevation:>7.0f} მ{slope_mean:>7.1f}°{density:>10.1f}')
''')

code(r'''
def group(low, high):
    selected = [r[3] for r in rows if low <= r[2] < high]
    selected.sort()
    median = selected[len(selected) // 2] if selected else 0
    print(f'  დახრა {low:>2}–{high:<2}°: {len(selected):>2} მუნიციპალიტეტი, მედიანური სიმჭიდროვე {median:6.1f} კაცი/კმ²')

for low, high in ((0, 8), (8, 14), (14, 40)):
    group(low, high)
''')

md(r'''
### რუკა 3: საქართველოს რელიეფი და დახრილობა მუნიციპალიტეტებად

აფხაზეთი და შიდა ქართლის ოკუპირებული ნაწილი რელიეფზე ჩვეულებრივ ჩანს. მუნიციპალური სტატისტიკა იქ არ არის: ჩართე შრეები „საშუალო დახრილობა“ და „მუნიციპალური მონაცემი არ არის“, და ეს ტერიტორიები ნაცრისფრად გამოჩნდება.
''')

code(r'''
GE_ELEVATION = [(0, '#1a9641', '0 მ'), (500, '#a6d96a', '500 მ'), (1200, '#ffffbf', '1200 მ'),
                (2000, '#d9a066', '2000 მ'), (3000, '#8c6d5a', '3000 მ'), (5000, '#ffffff', '5000 მ')]
pseudocolor(dem_ge, GE_ELEVATION)

BREAKS = [5, 10, 15, 20]
PALETTE = ['#ffffcc', '#c2e699', '#78c679', '#31a354', '#006837']

def features(layer, fields):
    to_wgs = QgsCoordinateTransform(layer.crs(), WGS, QgsProject.instance())
    out = []
    for f in layer.getFeatures():
        geom = QgsGeometry(f.geometry()).simplify(300)
        geom.transform(to_wgs)
        props = {n: None if f[n] == NULL else (round(f[n], 1) if isinstance(f[n], float) else f[n])
                 for n in fields}
        out.append({'type': 'Feature', 'properties': props, 'geometry': json.loads(geom.asJson(5))})
    return {'type': 'FeatureCollection', 'features': out}

m = new_map(center=(42.1, 43.5), zoom=7)
add_raster(m, dem_ge, 'რელიეფი', opacity=0.85, width=1400)
folium.GeoJson(
    features(municipalities, ['name', 'elev_mean', 'slope_mean']), name='საშუალო დახრილობა', show=False,
    style_function=lambda ft: {'fillColor': PALETTE[sum(ft['properties']['slope_mean'] >= b for b in BREAKS)],
                               'fillOpacity': 0.8, 'color': '#333', 'weight': 0.7},
    tooltip=folium.GeoJsonTooltip(fields=['name', 'elev_mean', 'slope_mean'],
                                  aliases=['მუნიციპალიტეტი', 'საშ. სიმაღლე, მ', 'საშ. დახრა, °'])).add_to(m)
folium.GeoJson(
    features(vector('no_data'), ['name']), name='მუნიციპალური მონაცემი არ არის', show=False,
    style_function=lambda ft: {'fillColor': '#bdbdbd', 'fillOpacity': 0.85, 'color': 'white', 'weight': 1},
    tooltip=folium.GeoJsonTooltip(fields=['name'], aliases=['მონაცემი არ არის'])).add_to(m)
legend(m, 'სიმაღლე', [(c, t) for _, c, t in GE_ELEVATION])
legend(m, 'საშუალო დახრა', list(zip(PALETTE, ['< 5°', '5–10°', '10–15°', '15–20°', '≥ 20°'])), side='right')
show_map(m, 'georgia.html')
''')

md(r'''
## სავარჯიშოები

**სავალდებულო (სილაბუსის დავალება):** იზოხაზებიდან მიიღე DEM, Slope და Aspect რასტრები და აჩვენე leafmap-ის რუკაზე.

1. ააგე იზოხაზები 25 მ-ის ბიჯით და შეადარე შეცდომა 50 მ-ის ბიჯისას.
2. `native:slope` და `gdal:slope` ერთსა და იმავე DEM-ზე შეადარე.
3. იპოვე სამხრეთისკენ მიმართული და 10°-ზე ნაკლები დახრილობის ფართობი (მზის პანელებისთვის) `gdal:rastercalculator`-ით.
4. `dem_georgia_250m.tif`-ზე დათვალე, ქვეყნის რა ნაწილია 2000 მ-ზე მაღლა.
5. დაამატე რუკას 1000 მ-იანი იზოხაზები მთელი საქართველოსთვის.

## თვითშემოწმება

<details>
<summary>რატომ ვზომავთ დახრილობას პროექციულ (მეტრულ) სისტემაში?</summary>

დახრა სიმაღლის ცვლილებისა და ჰორიზონტალური მანძილის შეფარდებაა; ორივე ერთ ერთეულში (მეტრში) უნდა იყოს.

</details>

<details>
<summary>რატომ იზრდება შეცდომა იზოხაზების ბიჯის ზრდასთან?</summary>

ორ იზოხაზს შორის რელიეფის ფორმა უცნობია და TIN მას სიბრტყით ცვლის; რაც უფრო დიდია ბიჯი, მით მეტი ფორმა იკარგება.

</details>

<details>
<summary>რას ნიშნავს ექსპოზიცია 270°?</summary>

ფერდობი დასავლეთისკენ არის მიმართული.

</details>

<details>
<summary>რატომ არ შეიძლება 30 მ და 250 მ მოდელის დახრილობების პირდაპირი შედარება?</summary>

დიდი უჯრედი რელიეფს ასწორებს, ამიტომ დახრილობა სისტემატურად ნაკლები გამოდის.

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
                    'PyQGIS_topics', 'jupyter', 'dem_slope_aspect_leafmap.ipynb')
with open(path, 'w', encoding='utf-8') as fh:
    json.dump(nb, fh, ensure_ascii=False, indent=1)
    fh.write('\n')
print(len(cells), 'cells ->', os.path.normpath(path))
