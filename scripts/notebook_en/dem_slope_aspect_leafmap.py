MD = {}
MD[0] = r'''
# Digital elevation model, slope and aspect with PyQGIS, visualised with leafmap

Questions this notebook answers (the Kazbegi area and the whole of Georgia):

1. How do we get **contour lines** from an elevation model, and how do we build a **DEM** back from them?
2. How accurate is such a model, and how does the contour interval affect it?
3. Where are the steep slopes and which way do they face?
4. Which municipality is the most mountainous, and how does that relate to population density?

```mermaid
flowchart LR
    A[SRTM DEM] -->|gdal:contour| B[Contours]
    B -->|TIN interpolation| C[DEM]
    C --> D[Slope]
    C --> E[Aspect]
    D --> F[Classes and areas]
    E --> F
    F --> G[leafmap map]
```

| Term | Meaning |
|---|---|
| **DEM** | a raster in which every cell value is an elevation |
| **Contour line** | a line joining points of equal elevation |
| **Slope** | steepness of the surface in degrees (0 = flat) |
| **Aspect** | the direction a slope faces: 0° north, 90° east, 180° south |
'''
MD[1] = r'''
## Data sources

| Data | Source | Link |
|---|---|---|
| Elevation (DEM) | NASA SRTM, 1 arc-second (SRTMGL1), public domain | [NASA Earthdata](https://www.earthdata.nasa.gov/data/catalog/lpcloud-srtmgl1-003), [DOI](https://doi.org/10.5067/MEASURES/SRTM/SRTMGL1.003) |
| Region and municipality boundaries | © OpenStreetMap contributors ([ODbL](https://www.openstreetmap.org/copyright)), extract of 2026-10-13 | [Geofabrik: Georgia](https://download.geofabrik.de/europe/georgia.html) |
| Population (municipalities, regions) | **Primary source: National Statistics Office of Georgia (Geostat)**, 2024 Population Census (14 Nov 2024) | [Table (XLSX)](https://www.geostat.ge/media/80611/2.-Population-of-Georgia-by-self-governed-units,-urban-rural-settlements-and-sex.xlsx), [final census results (PDF)](https://www.geostat.ge/media/78282/2024-Population-and-Agricultural-Census-of-Georgia-Finalized-results.pdf) |
| Basemap | OpenStreetMap tiles (background only) | [openstreetmap.org](https://www.openstreetmap.org/) |

The boundaries are processed for teaching use: Abkhazia and Shida Kartli are integral parts of the territory of Georgia.

**Documentation:** [leafmap](https://leafmap.org), [PyQGIS Developer Cookbook](https://docs.qgis.org/latest/en/docs/pyqgis_developer_cookbook/), [Processing algorithms](https://docs.qgis.org/latest/en/docs/user_manual/processing_algs/).

**Installation:** [setting up Jupyter Notebook and the QGIS plugin](../installation/).
'''
MD[2] = r'''
## Preparing the environment

### a) Standalone JupyterLab (recommended)

```bash
python3 -m venv --system-site-packages ~/qgis-jupyter
~/qgis-jupyter/bin/pip install jupyterlab leafmap folium "numpy<2"
~/qgis-jupyter/bin/jupyter lab
```

`"numpy<2"` is needed if your system QGIS was built with NumPy 1.x: a newer NumPy breaks its raster tools. On Windows open the **OSGeo4W Shell** and run `python -m pip install jupyterlab leafmap folium`.

### b) The QGIS Notebook plugin

`Plugins → Manage and Install Plugins → Notebook` (OpenGeos). leafmap must be installed into QGIS's Python. The plugin cannot display a map, so `show_map()` opens the HTML file in your browser.
'''
MD[5] = r'''
## Data

| File | Contents |
|---|---|
| `dem_kazbegi_30m.tif` | 18 × 18 km near Kazbegi, 30 m cells |
| `dem_georgia_250m.tif` | the whole of Georgia, 250 m cells (mean elevation) |
| `topic06.gpkg` | municipalities, regions and the territory without data (OSM) |
| `geostat_population_2024.csv` | population (Geostat, 2024) |

Elevation: **NASA SRTM** (1 arc-second), public domain. Coordinate system: UTM 38N (EPSG:32638).
'''
MD[7] = r'''
## leafmap: showing a raster on a map

leafmap is a Python mapping library. Here we use its **folium** variant: the map is ordinary HTML and also works on a web page.

A raster is shown like this:

1. we draw it with QGIS symbology (colours) as an image in **Web Mercator** (EPSG:3857), the system of web maps;
2. we place the image on the map within its bounds (`ImageOverlay`).
'''
MD[9] = r'''
## 1. Contour lines from a DEM

`gdal:contour`: `INTERVAL` is the height step between contours, `FIELD_NAME` the field that receives the elevation.
'''
MD[11] = r'''
## 2. A DEM from contour lines (TIN interpolation)

This is the key step here. A **TIN** joins the contour vertices into triangles and takes each cell's elevation from the plane of its triangle.

`INTERPOLATION_DATA` is a string: `layer::~::0::~::field index::~::1`. The final `1` means the layer consists of structure lines.
'''
MD[13] = r'''
### How accurate is it? The effect of the interval

We subtract the original SRTM from the rebuilt model. In `gdal:rastercalculator`, `abs(A-B)` is the error of every cell.
'''
MD[15] = r'''
Denser contours give a more accurate model. The largest errors are usually on summits and in deep valleys, where information is lost between the last contour and the real point.

### Map 1: elevation and contours
'''
MD[17] = r'''
## 3. Slope and aspect

We calculate them on the model **built from the contours**. `gdal:slope` returns slope in degrees, `gdal:aspect` returns direction from 0 to 360°; a flat cell gets `-9999` (no data).
'''
MD[19] = r'''
## 4. Classes and areas

`native:reclassifybytable` turns continuous values into classes. `TABLE` consists of triples: `[min, max, new value, ...]`.
'''
MD[21] = r'''We split aspect into four directions. North covers two intervals (315–360 and 0–45), so both get the same code.'''
MD[23] = r'''The four directions add up to less than the slope classes: a flat cell has no direction. In a TIN such places are often artificial: if all three vertices of a triangle lie on one contour, the triangle is horizontal (especially on summits, ridges and valley floors).'''
MD[24] = r'''
### Map 2: slope and aspect

A classified raster is coloured with `QgsPalettedRasterRenderer`: one value, one colour. Switch the layers in the top right corner.
'''
MD[26] = r'''
## 5. The whole of Georgia: relief and population

On the 250 m model we calculate slope, and with `native:zonalstatisticsfb` the mean elevation and slope of each municipality.

> Coarse cells **reduce** slope: do not compare degrees from the 250 m and the 30 m models.
'''
MD[29] = r'''
### Map 3: relief of Georgia and slope by municipality

Abkhazia and the occupied part of Shida Kartli appear on the relief as usual. There are no municipal statistics there: switch on the layers "Mean slope" and "No municipal data" and these territories show in grey.
'''
MD[31] = r'''
## Exercises

**Main task:** from contour lines obtain DEM, slope and aspect rasters and show them on a leafmap map.

1. Build contours at a 25 m interval and compare the error with that of 50 m.
2. Compare `native:slope` and `gdal:slope` on the same DEM.
3. With `gdal:rastercalculator` find the area that faces south and is less steep than 10° (for solar panels).
4. On `dem_georgia_250m.tif` calculate what share of the country is above 2000 m.
5. Add 1000 m contours for the whole of Georgia to the map.

## Check yourself

<details>
<summary>Why do we measure slope in a projected (metric) system?</summary>

Slope is the ratio of height change to horizontal distance; both must be in the same unit (metres).

</details>

<details>
<summary>Why does the error grow with the contour interval?</summary>

The shape of the terrain between two contours is unknown and the TIN replaces it with a plane; the larger the interval, the more shape is lost.

</details>

<details>
<summary>What does an aspect of 270° mean?</summary>

The slope faces west.

</details>

<details>
<summary>Why can't slopes of the 30 m and 250 m models be compared directly?</summary>

Large cells smooth the terrain, so slope comes out systematically lower.

</details>
'''
KEEP = {'შიდა ქართლი', 'აფხაზეთის ავტონომიური რესპუბლიკა', 'მცხეთა-მთიანეთი'}
CODE = {
    6: [("print(f'ზომა: {dem.width()} × {dem.height()} უჯრედი, უჯრედი {dem.rasterUnitsPerPixelX():.0f} მ')", "print(f'Size: {dem.width()} × {dem.height()} cells, cell {dem.rasterUnitsPerPixelX():.0f} m')"),
        ("print(f'სიმაღლე: {s.minimumValue:.0f} – {s.maximumValue:.0f} მ, საშუალო {s.mean:.0f} მ')", "print(f'Elevation: {s.minimumValue:.0f} – {s.maximumValue:.0f} m, mean {s.mean:.0f} m')")],
    8: [('"""stops: [(მნიშვნელობა, ფერი, წარწერა)]; discrete=True — მკვეთრი კლასები."""', '"""stops: [(value, colour, label)]; discrete=True — sharp classes."""'),
        ('"""ხატავს შრეს PNG-ად და აბრუნებს (გზა, [[სამხრეთი, დასავლეთი], [ჩრდილოეთი, აღმოსავლეთი]])."""', '"""Draws the layer as a PNG and returns (path, [[south, west], [north, east]])."""'),
        ('# ფონი გამჭვირვალე', '# transparent background'),
        ('"""items: [(ფერი, წარწერა)]"""', '"""items: [(colour, label)]"""'),
        ("'1300 მ'", "'1300 m'"), ("'2000 მ'", "'2000 m'"), ("'2700 მ'", "'2700 m'"), ("'3400 მ'", "'3400 m'"), ("'4200 მ'", "'4200 m'"), ("'5000 მ'", "'5000 m'")],
    10: [("print(f'ხაზი: {iso.featureCount()}, დონე: {len(levels)} ({levels[0]:.0f} – {levels[-1]:.0f} მ)')", "print(f'Lines: {iso.featureCount()}, levels: {len(levels)} ({levels[0]:.0f} – {levels[-1]:.0f} m)')")],
    12: [("print(f'ზომა: {dem_tin.width()} × {dem_tin.height()}, სიმაღლე {s.minimumValue:.0f} – {s.maximumValue:.0f} მ')", "print(f'Size: {dem_tin.width()} × {dem_tin.height()}, elevation {s.minimumValue:.0f} – {s.maximumValue:.0f} m')")],
    14: [('# 3 = საერთო ფართობი', '# 3 = common area'),
         ("print(f\"{'ბიჯი':>6}{'ხაზი':>8}{'საშ. შეცდომა':>16}{'მაქს. შეცდომა':>16}\")", "print(f\"{'Step':>6}{'Lines':>8}{'Mean error':>16}{'Max error':>16}\")"),
         ("print(f'{interval:>5}მ{lines.featureCount():>8}{e.mean:>14.1f} მ{e.maximumValue:>14.0f} მ')", "print(f'{interval:>5}m{lines.featureCount():>8}{e.mean:>14.1f} m{e.maximumValue:>14.0f} m')")],
    16: [('"""რუკაზე მხოლოდ მთავარ იზოხაზებს ვაჩვენებთ (ყოველ `every` მეტრში), გამარტივებულად."""', '"""The map shows only the main contours (every `every` metres), simplified."""'),
         ("aliases=['სიმაღლე, მ']", "aliases=['Elevation, m']"), ("'სიმაღლე (SRTM)'", "'Elevation (SRTM)'"),
         ("'იზოხაზები, 500 მ'", "'Contours, 500 m'"), ("legend(m, 'სიმაღლე',", "legend(m, 'Elevation',")],
    18: [("(slope, 'დახრილობა'), (aspect, 'ექსპოზიცია')", "(slope, 'Slope'), (aspect, 'Aspect')"),
         ("print(f'{title:12} მინ {s.minimumValue:6.1f}  მაქს {s.maximumValue:6.1f}  საშუალო {s.mean:6.1f}')", "print(f'{title:12} min {s.minimumValue:6.1f}  max {s.maximumValue:6.1f}  mean {s.mean:6.1f}')")],
    20: [("print(f'  {label:26}{km2:8.1f} კმ²{km2 / total:8.1%}')", "print(f'  {label:26}{km2:8.1f} km²{km2 / total:8.1%}')"),
         ("'0–10° (ბრტყელი, სუსტი)'", "'0–10° (flat, gentle)'"), ("'10–25° (საშუალო)'", "'10–25° (moderate)'"), ("'25–35° (ციცაბო)'", "'25–35° (steep)'"), ("'35° და მეტი (ძალიან)'", "'35° and more (very)'"),
         ("# min <= value < max", "# min <= value < max")],
    22: [("{1: 'ჩრდილოეთი', 2: 'აღმოსავლეთი', 3: 'სამხრეთი', 4: 'დასავლეთი'}", "{1: 'North', 2: 'East', 3: 'South', 4: 'West'}")],
    25: [("'რელიეფის ჩრდილი'", "'Hillshade'"), ("slope_classes, 'დახრილობა'", "slope_classes, 'Slope'"), ("aspect_classes, 'ექსპოზიცია'", "aspect_classes, 'Aspect'"), ("legend(m, 'დახრილობა',", "legend(m, 'Slope',")],
    27: [('# 2 = საშუალო', '# 2 = mean'),
         ("rows = [(f['name'],", "name_en = {}\nwith open(DATA / 'geostat_population_2024.csv', encoding='utf-8') as f:\n    name_en = {r['name']: r['name_en'] for r in csv.DictReader(f)}\n\nrows = [(name_en[f['name']],"),
         ("population[f['name']] / (f.geometry().area() / 1e6)) for f in municipalities.getFeatures()]",
          "population[f['name']] / (f.geometry().area() / 1e6)) for f in municipalities.getFeatures()]\n\n"
          "# English names for the map tooltips\ncolumn = municipalities.fields().indexOf('name')\n"
          "municipalities.dataProvider().changeAttributeValues(\n    {f.id(): {column: name_en[f['name']]} for f in municipalities.getFeatures()})"),
         ("print(f\"{'ყველაზე მთიანი':30}{'სიმაღლე':>9}{'დახრა':>8}{'კაცი/კმ²':>10}\")", "print(f\"{'Most mountainous':30}{'Height':>9}{'Slope':>8}{'people/km²':>11}\")"),
         ("print(f'{name:30}{elevation:>7.0f} მ{slope_mean:>7.1f}°{density:>10.1f}')", "print(f'{name:30}{elevation:>7.0f} m{slope_mean:>7.1f}°{density:>11.1f}')")],
    28: [("print(f'  დახრა {low:>2}–{high:<2}°: {len(selected):>2} მუნიციპალიტეტი, მედიანური სიმჭიდროვე {median:6.1f} კაცი/კმ²')", "print(f'  slope {low:>2}–{high:<2}°: {len(selected):>2} municipalities, median density {median:6.1f} people/km²')")],
    30: [("m = new_map(center=(42.1, 43.5), zoom=7)",
          "no_data = features(vector('no_data'), ['name'])\nfor feature in no_data['features']:\n"
          "    feature['properties']['name'] = NO_DATA_EN[feature['properties']['name']]\n\n"
          "m = new_map(center=(42.1, 43.5), zoom=7)"),
         ("features(vector('no_data'), ['name']), name=", "no_data, name="),
         ("GE_ELEVATION = [", "NO_DATA_EN = {'შიდა ქართლი': 'Shida Kartli', 'აფხაზეთის ავტონომიური რესპუბლიკა': 'Abkhazia',\n"
          "              'მცხეთა-მთიანეთი': 'Mtskheta-Mtianeti'}\nGE_ELEVATION = ["),
         ("'0 მ'", "'0 m'"), ("'500 მ'", "'500 m'"), ("'1200 მ'", "'1200 m'"), ("'2000 მ'", "'2000 m'"), ("'3000 მ'", "'3000 m'"), ("'5000 მ'", "'5000 m'"),
         ("'რელიეფი'", "'Relief'"), ("name='საშუალო დახრილობა'", "name='Mean slope'"),
         ("aliases=['მუნიციპალიტეტი', 'საშ. სიმაღლე, მ', 'საშ. დახრა, °']", "aliases=['Municipality', 'Mean elevation, m', 'Mean slope, °']"),
         ("name='მუნიციპალური მონაცემი არ არის'", "name='No municipal data'"), ("aliases=['მონაცემი არ არის']", "aliases=['No data']"),
         ("legend(m, 'სიმაღლე',", "legend(m, 'Elevation',"), ("legend(m, 'საშუალო დახრა',", "legend(m, 'Mean slope',")],
}
