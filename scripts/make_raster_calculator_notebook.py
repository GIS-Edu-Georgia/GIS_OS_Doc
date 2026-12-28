"""„რასტრული კალკულატორის“ notebook-ის აწყობა (ქართული; ინგლისური: make_english_notebooks.py).

გაშვება:  python3 scripts/make_raster_calculator_notebook.py
შემდეგ:   jupyter nbconvert --to notebook --execute --inplace <notebook>
მონაცემები: topic09_data.zip (SRTM DEM, OSM საზღვრები, საქსტატი).
"""
import json
from pathlib import Path

NAME = 'raster_calculator_folium'
CELLS = []


def md(text):
    CELLS.append(('markdown', text.strip('\n')))


def code(text):
    CELLS.append(('code', text.strip('\n')))


md(r'''
# რასტრული კალკულატორი PyQGIS-ით: ზონების გამოყოფა, ვიზუალიზაცია Folium-ით

რასტრული კალკულატორი უჯრედებზე ასრულებს არითმეტიკასა და ლოგიკურ პირობებს. ამ notebook-ში დახრილობისა და ექსპოზიციის მონაცემებიდან ვპასუხობთ კითხვებს:

1. სად არის სამხრეთისკენ მიმართული, ნაკლებად დახრილი ფერდობები (მაგ. მზის პანელებისთვის)?
2. სად არის ბრტყელი ადგილი, რომელიც ძალიან მაღლაც არ არის?
3. როგორ გავაერთიანოთ რამდენიმე პირობა ერთ ზონების რუკად?
4. როგორ ვაქციოთ ზონა პოლიგონებად და დავთვალოთ ფართობი?
5. საქართველოს რომელ მუნიციპალიტეტშია ასეთი ფერდობების ყველაზე დიდი წილი?

```mermaid
flowchart LR
    A[DEM] --> B[დახრილობა]
    A --> C[ექსპოზიცია]
    B --> D[რასტრული კალკულატორი]
    C --> D
    A --> D
    D --> E[ზონების რასტრი 0 / 1]
    E --> F[sieve: წვრილი ლაქების მოცილება]
    F --> G[polygonize: პოლიგონები]
    E --> H[ზონალური სტატისტიკა]
    G --> I[Folium რუკა]
    H --> I
```

| ხელსაწყო | სად გამოგადგება |
|---|---|
| `QgsRasterCalculator` | PyQGIS კლასი; იგივე, რაც მენიუში **Raster → Raster Calculator** |
| `gdal:rastercalculator` | Processing ალგორითმი; ფორმულა NumPy-ის სინტაქსით |
| NumPy | სრული კონტროლი მასივებზე |
''')

md(r'''
## მონაცემების წყაროები

| მონაცემი | წყარო | ბმული |
|---|---|---|
| სიმაღლეები (DEM) | NASA SRTM, 1 arc-second (SRTMGL1), საჯარო საკუთრება | [NASA Earthdata](https://www.earthdata.nasa.gov/data/catalog/lpcloud-srtmgl1-003), [DOI](https://doi.org/10.5067/MEASURES/SRTM/SRTMGL1.003) |
| მუნიციპალიტეტების საზღვრები | © OpenStreetMap contributors ([ODbL](https://www.openstreetmap.org/copyright)), 2026-10-13-ის ამონაწერი | [Geofabrik: Georgia](https://download.geofabrik.de/europe/georgia.html) |
| საბაზო რუკა | OpenStreetMap-ის ფილები (მხოლოდ ფონი) | [openstreetmap.org](https://www.openstreetmap.org/) |

საზღვრები დამუშავებულია სასწავლოდ: აფხაზეთი და შიდა ქართლი საქართველოს ტერიტორიის შემადგენელი ნაწილებია.

**დოკუმენტაცია:** [Raster Calculator](https://docs.qgis.org/latest/en/docs/user_manual/working_with_raster/raster_analysis.html#raster-calculator), [PyQGIS Developer Cookbook](https://docs.qgis.org/latest/en/docs/pyqgis_developer_cookbook/raster.html), [Folium](https://python-visualization.github.io/folium/).

**ინსტალაცია:** [Jupyter Notebook-ისა და QGIS plugin-ის დაყენება](../installation/).
''')

md(r'''
## გარემოს მომზადება

```bash
python3 -m venv --system-site-packages ~/qgis-jupyter
~/qgis-jupyter/bin/pip install jupyterlab folium "numpy<2"
~/qgis-jupyter/bin/jupyter lab
```

Windows-ზე გახსენი **OSGeo4W Shell** და გაუშვი `python -m pip install jupyterlab folium`. QGIS-ის **Notebook** plugin რუკას ვერ აჩვენებს, ამიტომ `show_map()` HTML ფაილს ბრაუზერში ხსნის.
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
    condacolab.install(dependencies={'qgis': '3.44.*', 'folium': '*'})
''')

code(r'''
import os
import sys
import csv
import json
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
    QgsMapRendererParallelJob, QgsPalettedRasterRenderer,
)
from qgis.analysis import QgsRasterCalculator, QgsRasterCalculatorEntry
from qgis.PyQt.QtCore import QSize
from qgis.PyQt.QtGui import QColor
from osgeo import gdal
import numpy as np

gdal.UseExceptions()
print('QGIS', Qgis.QGIS_VERSION)
''')

md(r'''
## მონაცემები

`dem_kazbegi_30m.tif` (18 × 18 კმ ყაზბეგთან, უჯრედი 30 მ) და `dem_georgia_250m.tif` (მთელი საქართველო, უჯრედი 250 მ). კოორდინატთა სისტემა UTM 38N (EPSG:32638).
''')

code(r'''
URL = 'https://osdoc.qgis.ge/Programming/PyQGIS/sample_data/topic_09/topic09_data.zip'
DATA = Path.home() / 'qgis_raster_calculator'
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

def derive(algorithm, source, output, **params):
    processing.run(algorithm, {'INPUT': source, 'BAND': 1, 'OUTPUT': str(output), **params})
    return raster(output, output.stem)

dem = raster(DATA / 'dem_kazbegi_30m.tif', 'dem')
slope = derive('gdal:slope', dem, DATA / 'slope.tif', SCALE=1, AS_PERCENT=False)
aspect = derive('gdal:aspect', dem, DATA / 'aspect.tif', TRIG_ANGLE=False, ZERO_FLAT=True)
hillshade = derive('gdal:hillshade', dem, DATA / 'hillshade.tif', Z_FACTOR=1, SCALE=1,
                   AZIMUTH=315, ALTITUDE=45)
cell_km2 = dem.rasterUnitsPerPixelX() * dem.rasterUnitsPerPixelY() / 1e6
print(f'{dem.width()} × {dem.height()} უჯრედი, უჯრედი {dem.rasterUnitsPerPixelX():.0f} მ')
''')

md(r'''
## 1. QgsRasterCalculator

რასტრს ფორმულაში ასე მივმართავთ: `სახელი@ბენდი`. ამ სახელს `QgsRasterCalculatorEntry` უკავშირებს შრეს.

პირობა `slope@1 < 15` თითო უჯრედისთვის **1**-ს (სრულდება) ან **0**-ს (არ სრულდება) აბრუნებს. `AND` / `OR` რამდენიმე პირობას აერთიანებს.

ექსპოზიცია 0–360°-ია: 0 ჩრდილოეთი, 90 აღმოსავლეთი, 180 სამხრეთი, 270 დასავლეთი. სამხრეთი აქ 135°–225° შუალედია. ბრტყელ უჯრედს მიმართულება არ აქვს: `ZERO_FLAT=True` მას 0-ს ანიჭებს, რომ კალკულატორში NoData არ გავრცელდეს.
''')

code(r'''
def calculate(formula, output, **layers):
    """formula-ში შრეები იწერება როგორც სახელი@1; layers: სახელი=შრე."""
    entries = []
    for name, layer in layers.items():
        entry = QgsRasterCalculatorEntry()
        entry.ref, entry.raster, entry.bandNumber = f'{name}@1', layer, 1
        entries.append(entry)
    first = entries[0].raster
    calculator = QgsRasterCalculator(formula, str(output), 'GTiff', first.extent(), first.crs(),
                                     first.width(), first.height(), entries,
                                     QgsProject.instance().transformContext())
    result = calculator.processCalculation()
    assert result == QgsRasterCalculator.Result.Success, calculator.lastError()
    return raster(output, output.stem)

def area_km2(layer):
    """იმ უჯრედების ფართობი, სადაც მნიშვნელობა 1-ია."""
    array = gdal.Open(layer.source()).ReadAsArray()
    return float((array == 1).sum()) * cell_km2

solar = calculate('(slope@1 < 15) AND (aspect@1 >= 135) AND (aspect@1 <= 225)',
                  DATA / 'solar.tif', slope=slope, aspect=aspect)
flat = calculate('(slope@1 < 5) AND (dem@1 < 2500)', DATA / 'flat.tif', slope=slope, dem=dem)

total = dem.width() * dem.height() * cell_km2
for layer, title in ((solar, 'სამხრეთის ნაზი ფერდობი'), (flat, 'ბრტყელი, 2500 მ-ზე დაბლა')):
    print(f'{title:28}{area_km2(layer):8.1f} კმ²{area_km2(layer) / total:8.1%}')
''')

md(r'''
## 2. იგივე სამი ხერხით

ერთი და იგივე პირობა შევასრულოთ `gdal:rastercalculator`-ითა და NumPy-ით და შევადაროთ. შედეგები უნდა ემთხვეოდეს: ასე ამოწმებ, რომ ფორმულა სწორად დაწერე.
''')

code(r'''
processing.run('gdal:rastercalculator', {
    'INPUT_A': slope, 'BAND_A': 1, 'INPUT_B': aspect, 'BAND_B': 1,
    'FORMULA': '(A<15)*(B>=135)*(B<=225)', 'NO_DATA': 255, 'RTYPE': 0,
    'OUTPUT': str(DATA / 'solar_gdal.tif')})
solar_gdal = raster(DATA / 'solar_gdal.tif', 'solar_gdal')

s = gdal.Open(slope.source()).ReadAsArray()
a = gdal.Open(aspect.source()).ReadAsArray()
solar_numpy = (s >= 0) & (s < 15) & (a >= 135) & (a <= 225)

print(f'QgsRasterCalculator : {area_km2(solar):7.2f} კმ²')
print(f'gdal:rastercalculator: {area_km2(solar_gdal):6.2f} კმ²')
print(f'NumPy               : {solar_numpy.sum() * cell_km2:7.2f} კმ²')
''')

md(r'''
## 3. ზონების რუკა: რამდენიმე პირობა ერთად

პირობის შედეგი რიცხვია (0 ან 1), ამიტომ თითო პირობას თავისი კოდი შეიძლება გავუმრავლოთ და შევკრიბოთ. პირობები აქ ისეა შერჩეული, რომ ერთმანეთს არ ფარავდეს.

> ზონების საზღვრები სასწავლოა. ეს არ არის საფრთხის ან მშენებლობის შეფასება: რეალურ გადაწყვეტილებას გეოლოგია, ნიადაგი, კლიმატი და კანონმდებლობა სჭირდება.
''')

code(r'''
ZONES = {1: 'ბრტყელი (< 5°)', 2: 'ნაზი, სამხრეთის (5–20°)', 3: 'ნაზი, სხვა მხარის (5–20°)',
         4: 'საშუალო (20–35°)', 5: 'ციცაბო (≥ 35°)'}
ZONE_COLORS = ['#1a9850', '#fee08b', '#d9ef8b', '#fdae61', '#a50026']

south = '((aspect@1 >= 135) AND (aspect@1 <= 225))'
gentle = '((slope@1 >= 5) AND (slope@1 < 20))'
formula = (f'1 * (slope@1 < 5) + 2 * ({gentle} AND {south}) + 3 * ({gentle} AND ({south} = 0))'
           ' + 4 * ((slope@1 >= 20) AND (slope@1 < 35)) + 5 * (slope@1 >= 35)')
zones = calculate(formula, DATA / 'zones.tif', slope=slope, aspect=aspect)

values = gdal.Open(zones.source()).ReadAsArray()
counted = sum((values == code).sum() for code in ZONES)
for code_, label in ZONES.items():
    n = (values == code_).sum()
    print(f'{label:28}{n * cell_km2:8.1f} კმ²{n / counted:8.1%}')
''')

md(r'''
## 4. რასტრიდან პოლიგონებამდე

კალკულატორის შედეგში ბევრი ერთუჯრედიანი „ლაქაა“. `gdal:sieve` მითითებულზე პატარა ჯგუფებს მეზობელ მნიშვნელობას ანიჭებს, `gdal:polygonize` კი დარჩენილს პოლიგონებად აქცევს.
''')

code(r'''
def patches(source, name, threshold=12):
    """threshold — უჯრედების მინიმალური რაოდენობა (12 უჯრედი ≈ 1 ჰა)."""
    cleaned = derive('gdal:sieve', source, DATA / f'{name}_sieve.tif',
                     THRESHOLD=threshold, EIGHT_CONNECTEDNESS=True, NO_MASK=True)
    path = DATA / f'{name}.gpkg'
    path.unlink(missing_ok=True)
    processing.run('gdal:polygonize', {
        'INPUT': cleaned, 'BAND': 1, 'FIELD': 'value', 'OUTPUT': str(path)})
    layer = QgsVectorLayer(str(path), name, 'ogr')
    assert layer.isValid(), path
    layer.setSubsetString('value = 1')
    return layer

solar_patches = patches(solar_gdal, 'solar_patches')
areas = sorted((f.geometry().area() / 1e4 for f in solar_patches.getFeatures()), reverse=True)
print(f'ნაკვეთი: {len(areas)}, ჯამური ფართობი {sum(areas) / 100:.1f} კმ²')
print('ხუთი უდიდესი (ჰა):', ', '.join(f'{x:,.0f}' for x in areas[:5]))
''')

md(r'''
## 5. რუკა: ზონები და ნაკვეთები

რასტრს QGIS-ის სიმბოლიზებით ვხატავთ სურათად ვებრუკების სისტემაში (EPSG:3857) და ვადებთ Folium რუკას. მარჯვენა ზედა კუთხეში შრეები გადართე.
''')

code(r'''
import folium

WGS = QgsCoordinateReferenceSystem('EPSG:4326')
MERCATOR = QgsCoordinateReferenceSystem('EPSG:3857')

def add_raster(m, layer, name, opacity=0.7, show=True, width=900):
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
    path = DATA / f'{Path(layer.source()).stem}.png'
    job.renderedImage().save(str(path))
    box = QgsCoordinateTransform(MERCATOR, WGS, QgsProject.instance()) \
        .transformBoundingBox(settings.visibleExtent())
    folium.raster_layers.ImageOverlay(
        str(path), name=name, opacity=opacity, show=show,
        bounds=[[box.yMinimum(), box.xMinimum()], [box.yMaximum(), box.xMaximum()]]).add_to(m)

def legend(m, title, items):
    rows = ''.join(f'<div><span style="display:inline-block;width:14px;height:14px;'
                   f'background:{c};margin-right:6px"></span>{t}</div>' for c, t in items)
    m.get_root().html.add_child(folium.Element(
        '<div style="position:absolute;bottom:24px;left:12px;z-index:1000;background:white;'
        f'color:#222;padding:8px 10px;border-radius:6px;font:13px sans-serif"><b>{title}</b>{rows}</div>'))

def show_map(m, filename):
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

def features(layer, fields=(), tolerance=15):
    to_wgs = QgsCoordinateTransform(layer.crs(), WGS, QgsProject.instance())
    out = []
    for f in layer.getFeatures():
        geom = QgsGeometry(f.geometry()).simplify(tolerance)
        geom.transform(to_wgs)
        out.append({'type': 'Feature', 'properties': {n: f[n] for n in fields},
                    'geometry': json.loads(geom.asJson(5))})
    return {'type': 'FeatureCollection', 'features': out}

def paletted(layer, labels, colors):
    classes = [QgsPalettedRasterRenderer.Class(v, QColor(c), labels[v]) for v, c in zip(labels, colors)]
    layer.setRenderer(QgsPalettedRasterRenderer(layer.dataProvider(), 1, classes))

paletted(zones, ZONES, ZONE_COLORS)

m = folium.Map(location=(42.68, 44.57), zoom_start=12, height=540)
add_raster(m, hillshade, 'რელიეფის ჩრდილი', opacity=1.0)
add_raster(m, zones, 'ზონები', opacity=0.55)
folium.GeoJson(features(solar_patches), name='სამხრეთის ნაზი ნაკვეთები', show=False,
               style_function=lambda ft: {'color': '#08306b', 'weight': 1, 'fillOpacity': 0.15}).add_to(m)
legend(m, 'ზონები', list(zip(ZONE_COLORS, ZONES.values())))
show_map(m, 'zones.html')
''')

md(r'''
## 6. მთელი საქართველო: წილი მუნიციპალიტეტებად

იგივე ფორმულას 250 მ-იან მოდელზე ვასრულებთ. 0/1 რასტრის **საშუალო** პოლიგონში ზუსტად ის წილია, სადაც პირობა სრულდება, ამიტომ `native:zonalstatisticsfb` პროცენტს პირდაპირ გვაძლევს.

> უხეში უჯრედი დახრილობას ამცირებს: ეს რიცხვები 30 მ-იანს არ შეადარო. მუნიციპალური საზღვრები ოკუპირებულ ტერიტორიებს არ მოიცავს; ისინი საქართველოს ნაწილია და რასტრში ჩვეულებრივ ითვლება.
''')

code(r'''
dem_ge = raster(DATA / 'dem_georgia_250m.tif', 'georgia')
slope_ge = derive('gdal:slope', dem_ge, DATA / 'slope_georgia.tif', SCALE=1, AS_PERCENT=False)
aspect_ge = derive('gdal:aspect', dem_ge, DATA / 'aspect_georgia.tif', TRIG_ANGLE=False, ZERO_FLAT=True)

# აქ იგივე პირობას NumPy-ით ვწერთ; ქვეყნის საზღვრებს გარეთ NoData (255) რჩება
dataset = gdal.Open(str(DATA / 'slope_georgia.tif'))
band = dataset.GetRasterBand(1)
s = band.ReadAsArray()
a = gdal.Open(str(DATA / 'aspect_georgia.tif')).ReadAsArray()
valid = s != band.GetNoDataValue()
result = np.where(valid, (s < 15) & (a >= 135) & (a <= 225), 255).astype(np.uint8)

out = gdal.GetDriverByName('GTiff').Create(str(DATA / 'solar_georgia.tif'),
                                           dataset.RasterXSize, dataset.RasterYSize, 1, gdal.GDT_Byte)
out.SetGeoTransform(dataset.GetGeoTransform())
out.SetProjection(dataset.GetProjection())
out.GetRasterBand(1).SetNoDataValue(255)
out.GetRasterBand(1).WriteArray(result)
out = None

layer = QgsVectorLayer(f"{DATA / 'topic06.gpkg'}|layername=municipalities", 'municipalities', 'ogr')
municipalities = processing.run('native:reprojectlayer', {
    'INPUT': layer, 'TARGET_CRS': 'EPSG:32638', 'OUTPUT': 'memory:'})['OUTPUT']
municipalities = processing.run('native:zonalstatisticsfb', {
    'INPUT': municipalities, 'INPUT_RASTER': str(DATA / 'solar_georgia.tif'), 'RASTER_BAND': 1,
    'COLUMN_PREFIX': 'solar_', 'STATISTICS': [2], 'OUTPUT': 'memory:'})['OUTPUT']

rows = sorted(({'name': f['name'], 'percent': 100 * f['solar_mean']} for f in municipalities.getFeatures()),
              key=lambda r: -r['percent'])
print('ყველაზე დიდი წილი:')
for r in rows[:8]:
    print(f"  {r['name']:32}{r['percent']:6.1f}%")
''')

code(r'''
BREAKS = [10, 15, 20, 25]
PALETTE = ['#ffffd4', '#fed98e', '#fe9929', '#d95f0e', '#993404']

percent = {r['name']: round(r['percent'], 1) for r in rows}
data = features(municipalities, ('name',), tolerance=300)
for feature in data['features']:
    feature['properties']['percent'] = percent[feature['properties']['name']]

m = folium.Map(location=(42.1, 43.5), zoom_start=7, height=540)
folium.GeoJson(
    data, name='სამხრეთის ნაზი ფერდობის წილი',
    style_function=lambda ft: {'fillColor': PALETTE[sum(ft['properties']['percent'] >= b for b in BREAKS)],
                               'fillOpacity': 0.85, 'color': '#333', 'weight': 0.7},
    tooltip=folium.GeoJsonTooltip(fields=['name', 'percent'], aliases=['მუნიციპალიტეტი', 'წილი, %'])).add_to(m)
legend(m, 'წილი ტერიტორიაში', list(zip(PALETTE, ['< 10%', '10–15%', '15–20%', '20–25%', '≥ 25%'])))
show_map(m, 'solar_share.html')
''')

md(r'''
## 7. ავტომატიზაცია და შენახვა

ერთი ფუნქცია სხვადასხვა ზღვრისთვის ზონას თავიდან ითვლის. შედეგი CSV-ში იწერება; `utf-8-sig` კოდირებით Excel ქართულ ასოებს სწორად ხსნის.
''')

code(r'''
def solar_area(max_slope):
    layer = calculate(f'(slope@1 < {max_slope}) AND (aspect@1 >= 135) AND (aspect@1 <= 225)',
                      DATA / f'solar_{max_slope}.tif', slope=slope, aspect=aspect)
    return area_km2(layer)

for limit in (5, 10, 15, 20, 30):
    print(f'დახრილობა < {limit:>2}°: {solar_area(limit):6.1f} კმ²')

with open(DATA / 'solar_by_municipality.csv', 'w', newline='', encoding='utf-8-sig') as f:
    writer = csv.DictWriter(f, fieldnames=['name', 'percent'])
    writer.writeheader()
    writer.writerows({'name': r['name'], 'percent': round(r['percent'], 1)} for r in rows)
print('შენახულია:', 'solar_by_municipality.csv')
''')

md(r'''
## სავარჯიშოები

**მთავარი დავალება:** დახრილობისა და ექსპოზიციის მონაცემებიდან გამოყავი ზონები რასტრული კალკულატორით.

1. გამოყავი ჩრდილოეთისკენ მიმართული 30–45° ფერდობები (გაითვალისწინე, რომ ჩრდილოეთი ორ ინტერვალზეა გაყოფილი).
2. დაამატე სიმაღლის პირობა: მხოლოდ 2000 მ-ზე დაბლა.
3. შეცვალე `patches()`-ის `threshold` (1, 12, 100) და შეადარე ნაკვეთების რაოდენობა.
4. იგივე ზონები ააგე QGIS-ის მენიუდან **Raster Calculator**-ით და შეადარე ფართობები.
5. ზონების პოლიგონები დააექსპორტე GeoJSON-ად.

## თვითშემოწმება

<details>
<summary>რას აბრუნებს პირობა slope@1 &lt; 15 რასტრულ კალკულატორში?</summary>

ახალ რასტრს: 1 იმ უჯრედებში, სადაც პირობა სრულდება, და 0 დანარჩენში.

</details>

<details>
<summary>რატომ ვერ ჩაიწერება ჩრდილოეთი ერთი შუალედით?</summary>

ექსპოზიცია წრიულია: ჩრდილოეთი 315–360° და 0–45°-ია, ამიტომ საჭიროა ორი პირობა `OR`-ით.

</details>

<details>
<summary>რისთვისაა sieve?</summary>

პატარა, შემთხვევითი ლაქების მოსაცილებლად, სანამ რასტრს პოლიგონებად ვაქცევთ.

</details>

<details>
<summary>რატომ არის 0/1 რასტრის საშუალო წილის ტოლი?</summary>

საშუალო არის ერთიანების რაოდენობა გაყოფილი ყველა უჯრედის რაოდენობაზე.

</details>
''')


def build():
    cells = []
    for kind, source in CELLS:
        cell = {'cell_type': kind, 'id': f'cell{len(cells):02d}', 'metadata': {},
                'source': source.splitlines(keepends=True)}
        if kind == 'code':
            cell.update(execution_count=None, outputs=[])
        cells.append(cell)
    return {'cells': cells, 'nbformat': 4, 'nbformat_minor': 5,
            'metadata': {'kernelspec': {'name': 'python3', 'display_name': 'Python 3', 'language': 'python'},
                         'language_info': {'name': 'python'}}}


if __name__ == '__main__':
    path = Path(__file__).resolve().parent.parent / 'docs/Programming/PyQGIS/PyQGIS_topics/jupyter' / f'{NAME}.ipynb'
    path.write_text(json.dumps(build(), ensure_ascii=False, indent=1) + '\n', encoding='utf-8')
    print(path)
