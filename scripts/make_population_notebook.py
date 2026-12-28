"""„მოსახლეობის სიმჭიდროვის“ notebook-ის აწყობა (ქართული და ინგლისური).

გაშვება:  python3 scripts/make_population_notebook.py
შედეგებიანი ვერსიისთვის შემდეგ (geopandas + ipyleaflet გარემოში) ორივე ფაილზე:
          jupyter nbconvert --to notebook --execute --inplace <notebook>

მონაცემები: მე-7 თემის ფაილი (საქსტატი 2024, OpenStreetMap).
"""
import json
import os

SOURCES_KA = r'''
| მონაცემი | წყარო | ბმული |
|---|---|---|
| მოსახლეობა | **პირველწყარო: საქართველოს სტატისტიკის ეროვნული სამსახური (საქსტატი)**, 2024 წლის მოსახლეობის აღწერა (14.11.2024) | [ცხრილი (XLSX)](https://www.geostat.ge/media/80611/2.-Population-of-Georgia-by-self-governed-units,-urban-rural-settlements-and-sex.xlsx), [აღწერის საბოლოო შედეგები (PDF)](https://www.geostat.ge/media/78282/2024-Population-and-Agricultural-Census-of-Georgia-Finalized-results.pdf) |
| საზღვრები | © OpenStreetMap contributors ([ODbL](https://www.openstreetmap.org/copyright)), 2026-10-13-ის ამონაწერი | [Geofabrik: Georgia](https://download.geofabrik.de/europe/georgia.html) |
| საბაზო რუკა | Esri World Shaded Relief (მხოლოდ ფონი) | [ArcGIS სერვისი](https://server.arcgisonline.com/ArcGIS/rest/services/World_Shaded_Relief/MapServer) |
'''
SOURCES_EN = r'''
| Data | Source | Link |
|---|---|---|
| Population | **Primary source: National Statistics Office of Georgia (Geostat)**, 2024 Population Census (14 Nov 2024) | [Table (XLSX)](https://www.geostat.ge/media/80611/2.-Population-of-Georgia-by-self-governed-units,-urban-rural-settlements-and-sex.xlsx), [final census results (PDF)](https://www.geostat.ge/media/78282/2024-Population-and-Agricultural-Census-of-Georgia-Finalized-results.pdf) |
| Boundaries | © OpenStreetMap contributors ([ODbL](https://www.openstreetmap.org/copyright)), extract of 2026-10-13 | [Geofabrik: Georgia](https://download.geofabrik.de/europe/georgia.html) |
| Basemap | Esri World Shaded Relief (background only) | [ArcGIS service](https://server.arcgisonline.com/ArcGIS/rest/services/World_Shaded_Relief/MapServer) |
'''

# (ტიპი, ქართული, ინგლისური); კოდის უჯრაში {ka|en} წყვილები T ლექსიკონიდან ივსება
CELLS = []


def md(ka, en):
    CELLS.append(('markdown', ka.strip('\n'), en.strip('\n')))


def code(source):
    CELLS.append(('code', source.strip('\n'), None))


md(r'''
# მოსახლეობის სიმჭიდროვის გამოთვლა და ვიზუალიზაცია

**GeoPandas + ipyleaflet** · QGIS არ სჭირდება: მუშაობს Google Colab-ში, Binder-სა და საკუთარ კომპიუტერზე.

ეს notebook **PyQGIS**-ის ანალოგიურ ამოცანას ასრულებს სუფთა Python-ში: საქსტატის მოსახლეობას აერთებს საზღვრებთან და ითვლის სიმჭიდროვეს მუნიციპალიტეტებისა და რეგიონების დონეზე.

$$D = \frac{P}{A}$$

**D** — სიმჭიდროვე (კაცი/კმ²), **P** — მოსახლეობა, **A** — ფართობი კმ²-ში.
''' + '\n## მონაცემების წყაროები\n' + SOURCES_KA + '''
საქსტატის აღწერა ოკუპირებულ ტერიტორიებს (აფხაზეთი და შიდა ქართლის ნაწილი) ვერ მოიცავს. ეს ტერიტორიები საქართველოს ნაწილია: რუკაზე ჩანს ნაცრისფრად, წარწერით „მონაცემი არ არის“.
''', r'''
# Calculating and mapping population density

**GeoPandas + ipyleaflet** · no QGIS needed: runs in Google Colab, Binder or on your own computer.

This notebook does the same task as the **PyQGIS** example in plain Python: it joins Geostat population figures to boundaries and calculates density for municipalities and regions.

$$D = \frac{P}{A}$$

**D** — density (people/km²), **P** — population, **A** — area in km².
''' + '\n## Data sources\n' + SOURCES_EN + '''
The Geostat census does not cover the occupied territories (Abkhazia and part of Shida Kartli). They are part of Georgia: the map shows them in grey, labelled "no data".
''')

md('## 1. ბიბლიოთეკები\n\nGoogle Colab-ში `geopandas` და `ipyleaflet` ჯერ უნდა დაყენდეს; სხვაგან ეს უჯრა არაფერს აკეთებს.',
   '## 1. Libraries\n\nOn Google Colab `geopandas` and `ipyleaflet` have to be installed first; elsewhere this cell does nothing.')

code(r'''
import importlib.util
import subprocess
import sys

missing = [p for p in ('geopandas', 'ipyleaflet') if importlib.util.find_spec(p) is None]
if missing and 'google.colab' in sys.modules:
    subprocess.run([sys.executable, '-m', 'pip', 'install', '-q', *missing], check=True)
''')

code(r'''
import json
import shutil
import urllib.request
import zipfile
from pathlib import Path

import geopandas as gpd
import pandas as pd
import ipyleaflet
import ipywidgets as widgets

print('geopandas', gpd.__version__, '| ipyleaflet', ipyleaflet.__version__)
''')

md('## 2. მონაცემები', '## 2. Data')

code(r'''
URL = 'https://osdoc.qgis.ge/Programming/PyQGIS/sample_data/topic_07/topic07_data.zip'
DATA = Path.home() / 'population_2024'
DATA.mkdir(exist_ok=True)

if not (DATA / 'topic07.gpkg').exists():
    archive = DATA / 'topic07_data.zip'
    local = Path('../../sample_data/topic_07') / archive.name
    if local.exists():
        shutil.copy(local, archive)
    else:
        urllib.request.urlretrieve(URL, archive)
    with zipfile.ZipFile(archive) as z:
        z.extractall(DATA)

municipalities = gpd.read_file(DATA / 'topic07.gpkg', layer='municipalities')
regions = gpd.read_file(DATA / 'topic07.gpkg', layer='regions')       # #FULL
population = pd.read_csv(DATA / 'geostat_population_2024.csv')
print(len(municipalities), len(regions), len(population))
'''.replace('       # #FULL', ''))

md('''## 3. ცხრილის მიერთება

`merge()` იგივეა, რაც QGIS-ში **Join attributes by field value**. აუცილებლად შეამოწმე, ხომ არ დარჩა მუნიციპალიტეტი წყვილის გარეშე.''',
   '''## 3. Joining the table

`merge()` is the same as **Join attributes by field value** in QGIS. Always check that no municipality was left without a match.''')

code(r'''
data = municipalities.merge(population, on='name', how='left', validate='one_to_one')
assert data['total'].notna().all(), data[data['total'].isna()]['name'].tolist()
print(f"{int(data['total'].sum()):,}")
''')

md('''## 4. ფართობი და სიმჭიდროვე

ფართობს გრადუსებში (EPSG:4326) ვერ დავთვლით, ამიტომ ჯერ მეტრულ სისტემაში (UTM 38N) გადავდივართ.''',
   '''## 4. Area and density

Area cannot be measured in degrees (EPSG:4326), so we first reproject to a metric system (UTM 38N).''')

code(r'''
data['area_km2'] = data.to_crs(32638).area / 1e6
data['density'] = data['total'] / data['area_km2']

columns = ['{NAME}', 'total', 'area_km2', 'density']
data.sort_values('density', ascending=False)[columns].head(8).round(1)
''')

code(r'''
data.sort_values('density')[columns].head(8).round(1)
''')

md('''## 5. რეგიონები

მუნიციპალიტეტებს რეგიონის ველით ვაჯამებთ (`groupby`). ფართობშიც მხოლოდ ის ტერიტორია შედის, სადაც აღწერა ჩატარდა: წინააღმდეგ შემთხვევაში სიმჭიდროვე ხელოვნურად შემცირდებოდა.''',
   '''## 5. Regions

We add up the municipalities by their region field (`groupby`). Only the territory covered by the census counts towards the area; otherwise density would be artificially low.''')

code(r'''
by_region = data.groupby('region')[['total', 'area_km2']].sum()
by_region['density'] = by_region['total'] / by_region['area_km2']

official = pd.read_csv(DATA / 'geostat_regions_2024.csv').set_index('region')['total']
assert (by_region['total'] - official.reindex(by_region.index)).abs().max() == 0   # {CHECK}

by_region.sort_values('density', ascending=False).round(1)
''')

md('''## 6. რუკა

თითო ობიექტის ფერს კლასის საზღვრებით ვირჩევთ. ჯერ იხატება მთელი ქვეყანა ნაცრისფრად, ზემოდან კი მონაცემიანი მუნიციპალიტეტები. კურსორის მიტანისას (გაშვებულ notebook-ში) ჩანს სახელი და სიმჭიდროვე.''',
   '''## 6. Map

Each feature gets a colour from class breaks. The whole country is drawn in grey first, then the municipalities with data on top. In a running notebook, hovering shows the name and density.''')

code(r'''
BREAKS = [20, 40, 80, 300]
COLORS = ['#ffffb2', '#fecc5c', '#fd8d3c', '#f03b20', '#bd0026']
LABELS = ['< 20', '20–40', '40–80', '80–300', '≥ 300']
GREY = '#bdbdbd'
RELIEF = ('https://server.arcgisonline.com/ArcGIS/rest/services/World_Shaded_Relief/'
          'MapServer/tile/{z}/{y}/{x}')

def layer(frame, fill, name, columns=()):
    shapes = frame[[*columns, 'geometry']].copy()
    shapes['geometry'] = shapes.geometry.simplify(0.003)
    collection = json.loads(shapes.to_json())
    for feature, color in zip(collection['features'], fill):
        feature['properties']['style'] = {'color': '#555555', 'weight': 0.8,
                                          'fillColor': color, 'fillOpacity': 0.85}
    return ipyleaflet.GeoJSON(data=collection, name=name, hover_style={'weight': 3})

def density_map(frame, field):
    m = ipyleaflet.Map(center=(42.15, 43.5), zoom=7, scroll_wheel_zoom=True,
                       basemap=ipyleaflet.TileLayer(url=RELIEF, attribution='Tiles © Esri'))
    m.layout.height = '540px'
    m.add(layer(regions, [GREY] * len(regions), '{NODATA}'))

    fill = [COLORS[sum(v >= b for b in BREAKS)] for v in frame['density']]
    shapes = layer(frame, fill, '{DENSITY}', [field, 'density'])
    info = widgets.HTML('{HOVER}')

    def on_hover(feature, **kwargs):
        p = feature['properties']
        info.value = f"<b>{p[field]}</b><br>{p['density']:,.1f} {UNIT}"

    shapes.on_hover(on_hover)
    m.add(shapes)
    m.add(ipyleaflet.WidgetControl(widget=info, position='topright'))

    rows = ''.join(f'<div><span style="display:inline-block;width:14px;height:14px;background:{c};'
                   f'margin-right:6px"></span>{t}</div>' for c, t in
                   zip(COLORS + [GREY], LABELS + ['{NODATA}']))
    m.add(ipyleaflet.WidgetControl(position='bottomleft', widget=widgets.HTML(
        f'<div style="padding:4px 8px"><b>{UNIT}</b>{rows}</div>')))
    m.add(ipyleaflet.LayersControl(position='bottomright'))
    return m

UNIT = '{UNIT}'
density_map(data, '{NAME}')
''')

code(r'''
region_shapes = data.dissolve(by='region', aggfunc={'total': 'sum', 'area_km2': 'sum'}).reset_index()
region_shapes['density'] = region_shapes['total'] / region_shapes['area_km2']
density_map(region_shapes, 'region')
''')

md('## 7. შედეგების შენახვა\n\nGeoJSON პირდაპირ იხსნება QGIS-ში; `utf-8-sig` კოდირების CSV-ს Excel ქართულად სწორად კითხულობს.',
   '## 7. Saving the results\n\nThe GeoJSON opens directly in QGIS; Excel reads the Georgian text correctly from a `utf-8-sig` CSV.')

code(r'''
data.to_file(DATA / 'population_density.geojson', driver='GeoJSON')
data.drop(columns='geometry').to_csv(DATA / 'population_density.csv', index=False, encoding='utf-8-sig')
print(*sorted(p.name for p in DATA.glob('population_density.*')), sep='\n')
''')

md('''## შეჯამება: PyQGIS და GeoPandas

| ოპერაცია | PyQGIS | GeoPandas |
|---|---|---|
| შრის გახსნა | `QgsVectorLayer(...)` | `gpd.read_file(...)` |
| ცხრილის მიერთება | `native:joinattributestable` | `merge()` |
| ფართობი | `$area` / `geometry().area()` | `to_crs(32638).area` |
| ჯამი ჯგუფებად | `native:aggregate` | `groupby().sum()` |
| შერწყმა | `native:dissolve` | `dissolve()` |
| ექსპორტი | `QgsVectorFileWriter` | `to_file()` |

## სავარჯიშოები

1. დათვალე სოფლის მოსახლეობის წილი (`rural / total`) და ააგე მისი რუკა.
2. შეცვალე კლასების საზღვრები კვანტილებით (`data['density'].quantile(...)`) და შეადარე რუკები.
3. რა შეიცვლება, თუ ფართობს EPSG:3857-ში დათვლი? რატომ?''',
   '''## Summary: PyQGIS and GeoPandas

| Operation | PyQGIS | GeoPandas |
|---|---|---|
| Open a layer | `QgsVectorLayer(...)` | `gpd.read_file(...)` |
| Join a table | `native:joinattributestable` | `merge()` |
| Area | `$area` / `geometry().area()` | `to_crs(32638).area` |
| Totals by group | `native:aggregate` | `groupby().sum()` |
| Merge shapes | `native:dissolve` | `dissolve()` |
| Export | `QgsVectorFileWriter` | `to_file()` |

## Exercises

1. Calculate the rural share of the population (`rural / total`) and map it.
2. Replace the class breaks with quantiles (`data['density'].quantile(...)`) and compare the maps.
3. What changes if you measure area in EPSG:3857? Why?''')

TEXT = {
    'ka': {'{NAME}': 'name', '{CHECK}': 'საქსტატის რეგიონულ ჯამს ემთხვევა',
           '{NODATA}': 'მონაცემი არ არის', '{DENSITY}': 'სიმჭიდროვე',
           '{HOVER}': 'მიიტანე კურსორი', '{UNIT}': 'კაცი/კმ²'},
    'en': {'{NAME}': 'name_en', '{CHECK}': 'matches the Geostat regional totals',
           '{NODATA}': 'No data', '{DENSITY}': 'Density',
           '{HOVER}': 'Hover over a shape', '{UNIT}': 'people/km²'},
}
# ინგლისური ვერსიისთვის რეგიონების სახელები
REGIONS_EN = r'''
# English region names
REGION_EN = {'თბილისი': 'Tbilisi', 'აჭარა': 'Adjara', 'გურია': 'Guria', 'იმერეთი': 'Imereti',
             'კახეთი': 'Kakheti', 'მცხეთა-მთიანეთი': 'Mtskheta-Mtianeti',
             'რაჭა-ლეჩხუმი და ქვემო სვანეთი': 'Racha-Lechkhumi and Kvemo Svaneti',
             'სამეგრელო-ზემო სვანეთი': 'Samegrelo-Zemo Svaneti', 'სამცხე-ჯავახეთი': 'Samtskhe-Javakheti',
             'ქვემო ქართლი': 'Kvemo Kartli', 'შიდა ქართლი': 'Shida Kartli', 'აფხაზეთი': 'Abkhazia'}
data['region'] = data['region'].replace(REGION_EN)
'''


def build(language):
    cells = []
    for kind, ka, en in CELLS:
        text = ka if language == 'ka' or kind == 'code' else en
        if kind == 'code':
            for key, value in TEXT[language].items():
                text = text.replace(key, value)
            if language == 'en' and 'by_region = data.groupby' in text:
                text = REGIONS_EN.strip('\n') + '\n\n' + text.replace(
                    ".set_index('region')['total']",
                    ".set_index('region')['total'].rename(index=REGION_EN)")
        cell = {'cell_type': kind, 'id': f'cell{len(cells):02d}', 'metadata': {},
                'source': text.splitlines(keepends=True)}
        if kind == 'code':
            cell.update(execution_count=None, outputs=[])
        cells.append(cell)
    return {'cells': cells, 'nbformat': 4, 'nbformat_minor': 5,
            'metadata': {'kernelspec': {'name': 'python3', 'display_name': 'Python 3', 'language': 'python'},
                         'language_info': {'name': 'python'}}}


folder = os.path.join(os.path.dirname(os.path.abspath(__file__)), '..', 'docs', 'Programming',
                      'PyQGIS', 'PyQGIS_topics', 'jupyter')
for language, suffix in (('ka', ''), ('en', '.en')):
    path = os.path.join(folder, f'population_density_ipyleaflet{suffix}.ipynb')
    with open(path, 'w', encoding='utf-8') as fh:
        json.dump(build(language), fh, ensure_ascii=False, indent=1)
        fh.write('\n')
    print(os.path.normpath(path))
