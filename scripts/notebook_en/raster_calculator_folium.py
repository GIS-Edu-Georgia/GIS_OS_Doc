MD = {}
MD[0] = r'''
# Raster calculator with PyQGIS: extracting zones, visualised with Folium

A raster calculator performs arithmetic and logical conditions cell by cell. In this notebook we answer questions using slope and aspect:

1. Where are gentle south-facing slopes (for example for solar panels)?
2. Where is flat ground that is not too high?
3. How do we combine several conditions into one zone map?
4. How do we turn a zone into polygons and measure its area?
5. Which municipality of Georgia has the largest share of such slopes?

```mermaid
flowchart LR
    A[DEM] --> B[Slope]
    A --> C[Aspect]
    B --> D[Raster calculator]
    C --> D
    A --> D
    D --> E[Zone raster 0 / 1]
    E --> F[sieve: remove tiny patches]
    F --> G[polygonize: polygons]
    E --> H[Zonal statistics]
    G --> I[Folium map]
    H --> I
```

| Tool | When to use it |
|---|---|
| `QgsRasterCalculator` | PyQGIS class; the same as **Raster → Raster Calculator** in the menu |
| `gdal:rastercalculator` | Processing algorithm; formula in NumPy syntax |
| NumPy | full control over the arrays |
'''
MD[1] = r'''
## Data sources

| Data | Source | Link |
|---|---|---|
| Elevation (DEM) | NASA SRTM, 1 arc-second (SRTMGL1), public domain | [NASA Earthdata](https://www.earthdata.nasa.gov/data/catalog/lpcloud-srtmgl1-003), [DOI](https://doi.org/10.5067/MEASURES/SRTM/SRTMGL1.003) |
| Municipality boundaries | © OpenStreetMap contributors ([ODbL](https://www.openstreetmap.org/copyright)), extract of 2026-10-13 | [Geofabrik: Georgia](https://download.geofabrik.de/europe/georgia.html) |
| Basemap | OpenStreetMap tiles (background only) | [openstreetmap.org](https://www.openstreetmap.org/) |

The boundaries are processed for teaching use: Abkhazia and Shida Kartli are integral parts of the territory of Georgia.

**Documentation:** [Raster Calculator](https://docs.qgis.org/latest/en/docs/user_manual/working_with_raster/raster_analysis.html#raster-calculator), [PyQGIS Developer Cookbook](https://docs.qgis.org/latest/en/docs/pyqgis_developer_cookbook/raster.html), [Folium](https://python-visualization.github.io/folium/).

**Installation:** [setting up Jupyter Notebook and the QGIS plugin](../installation/).
'''
MD[2] = r'''
## Preparing the environment

```bash
python3 -m venv --system-site-packages ~/qgis-jupyter
~/qgis-jupyter/bin/pip install jupyterlab folium "numpy<2"
~/qgis-jupyter/bin/jupyter lab
```

On Windows open the **OSGeo4W Shell** and run `python -m pip install jupyterlab folium`. The QGIS **Notebook** plugin cannot display a map, so `show_map()` opens an HTML file in your browser.
'''
MD[5] = r'''
## Data

`dem_kazbegi_30m.tif` (18 × 18 km near Kazbegi, 30 m cells) and `dem_georgia_250m.tif` (the whole of Georgia, 250 m cells). The coordinate system is UTM 38N (EPSG:32638).
'''
MD[7] = r'''
## 1. QgsRasterCalculator

A raster is referred to in a formula as `name@band`. A `QgsRasterCalculatorEntry` links that name to a layer.

The condition `slope@1 < 15` returns **1** (true) or **0** (false) for every cell. `AND` / `OR` combine several conditions.

Aspect runs from 0 to 360°: 0 is north, 90 east, 180 south, 270 west. South here means 135°–225°. A flat cell has no direction: `ZERO_FLAT=True` gives it 0, so that NoData does not spread through the calculator.
'''
MD[9] = r'''
## 2. The same in three ways

Let us run one condition with `gdal:rastercalculator` and NumPy too and compare. The results should match: this is how you check that a formula is written correctly.
'''
MD[11] = r'''
## 3. A zone map: several conditions at once

The result of a condition is a number (0 or 1), so each condition can be multiplied by its own code and added up. The conditions are chosen so that they do not overlap.

> The zone limits are teaching values. This is not a hazard or building assessment: a real decision needs geology, soils, climate and legislation.
'''
MD[13] = r'''
## 4. From raster to polygons

The result of the calculator has many single-cell "specks". `gdal:sieve` gives groups smaller than a limit the value of their neighbours, and `gdal:polygonize` turns what is left into polygons.
'''
MD[15] = r'''
## 5. Map: zones and patches

We draw the raster with QGIS symbology as an image in the web map system (EPSG:3857) and place it on a Folium map. Switch the layers in the top right corner.
'''
MD[17] = r'''
## 6. The whole of Georgia: share by municipality

We apply the same formula to the 250 m model. The **mean** of a 0/1 raster inside a polygon is exactly the share where the condition holds, so `native:zonalstatisticsfb` gives the percentage directly.

> Coarse cells reduce slope: do not compare these figures with the 30 m ones. Municipal boundaries do not cover the occupied territories; they are part of Georgia and are calculated in the raster as usual.
'''
MD[20] = r'''
## 7. Automation and saving

One function recalculates the zone for different limits. The result is written to CSV; with the `utf-8-sig` encoding Excel opens it correctly.
'''
MD[22] = r'''
## Exercises

**Main task:** extract zones from slope and aspect data with a raster calculator.

1. Extract north-facing slopes of 30–45° (note that north covers two intervals).
2. Add an elevation condition: only below 2000 m.
3. Change the `threshold` of `patches()` (1, 12, 100) and compare the number of patches.
4. Build the same zones with the **Raster Calculator** in the QGIS menu and compare the areas.
5. Export the zone polygons to GeoJSON.

## Check yourself

<details>
<summary>What does the condition slope@1 &lt; 15 return in a raster calculator?</summary>

A new raster: 1 in the cells where the condition holds and 0 in the others.

</details>

<details>
<summary>Why can't north be written as one interval?</summary>

Aspect is circular: north is 315–360° and 0–45°, so two conditions joined with `OR` are needed.

</details>

<details>
<summary>What is sieve for?</summary>

To remove small random patches before turning the raster into polygons.

</details>

<details>
<summary>Why does the mean of a 0/1 raster equal the share?</summary>

The mean is the number of ones divided by the number of all cells.

</details>
'''
CODE = {
    6: [("print(f'{dem.width()} × {dem.height()} უჯრედი, უჯრედი {dem.rasterUnitsPerPixelX():.0f} მ')", "print(f'{dem.width()} × {dem.height()} cells, cell {dem.rasterUnitsPerPixelX():.0f} m')")],
    8: [('"""formula-ში შრეები იწერება როგორც სახელი@1; layers: სახელი=შრე."""', '"""Layers are written as name@1 in the formula; layers: name=layer."""'),
        ('"""იმ უჯრედების ფართობი, სადაც მნიშვნელობა 1-ია."""', '"""Area of the cells whose value is 1."""'),
        ("(solar, 'სამხრეთის ნაზი ფერდობი'), (flat, 'ბრტყელი, 2500 მ-ზე დაბლა')", "(solar, 'Gentle south-facing slope'), (flat, 'Flat, below 2500 m')"),
        ("print(f'{title:28}{area_km2(layer):8.1f} კმ²{area_km2(layer) / total:8.1%}')", "print(f'{title:28}{area_km2(layer):8.1f} km²{area_km2(layer) / total:8.1%}')")],
    10: [("{area_km2(solar):7.2f} კმ²", "{area_km2(solar):7.2f} km²"), ("{area_km2(solar_gdal):6.2f} კმ²", "{area_km2(solar_gdal):6.2f} km²"), ("{solar_numpy.sum() * cell_km2:7.2f} კმ²", "{solar_numpy.sum() * cell_km2:7.2f} km²")],
    12: [("{1: 'ბრტყელი (< 5°)', 2: 'ნაზი, სამხრეთის (5–20°)', 3: 'ნაზი, სხვა მხარის (5–20°)',", "{1: 'Flat (< 5°)', 2: 'Gentle, south (5–20°)', 3: 'Gentle, other (5–20°)',"),
         ("4: 'საშუალო (20–35°)', 5: 'ციცაბო (≥ 35°)'}", "4: 'Moderate (20–35°)', 5: 'Steep (≥ 35°)'}"),
         ("{n * cell_km2:8.1f} კმ²", "{n * cell_km2:8.1f} km²")],
    14: [('"""threshold — უჯრედების მინიმალური რაოდენობა (12 უჯრედი ≈ 1 ჰა)."""', '"""threshold — minimum number of cells (12 cells ≈ 1 ha)."""'),
         ("print(f'ნაკვეთი: {len(areas)}, ჯამური ფართობი {sum(areas) / 100:.1f} კმ²')", "print(f'Patches: {len(areas)}, total area {sum(areas) / 100:.1f} km²')"),
         ("print('ხუთი უდიდესი (ჰა):',", "print('Five largest (ha):',")],
    16: [("'რელიეფის ჩრდილი'", "'Hillshade'"), ("zones, 'ზონები'", "zones, 'Zones'"), ("name='სამხრეთის ნაზი ნაკვეთები'", "name='Gentle south-facing patches'"),
         ("legend(m, 'ზონები',", "legend(m, 'Zones',"), ("print('რუკა შენახულია:', path)", "print('Map saved:', path)")],
    18: [('# აქ იგივე პირობას NumPy-ით ვწერთ; ქვეყნის საზღვრებს გარეთ NoData (255) რჩება', '# the same condition written with NumPy; outside the country border stays NoData (255)'),
         ("rows = sorted(({'name': f['name'],", "with open(DATA / 'geostat_population_2024.csv', encoding='utf-8') as f:\n    name_en = {r['name']: r['name_en'] for r in csv.DictReader(f)}\n\nrows = sorted(({'name': name_en[f['name']],"),
         ("print('ყველაზე დიდი წილი:')", "print('Largest share:')")],
    19: [("percent[feature['properties']['name']]", "percent[name_en[feature['properties']['name']]]\n    feature['properties']['name'] = name_en[feature['properties']['name']]"),
         ("name='სამხრეთის ნაზი ფერდობის წილი'", "name='Share of gentle south-facing slope'"),
         ("aliases=['მუნიციპალიტეტი', 'წილი, %']", "aliases=['Municipality', 'Share, %']"),
         ("legend(m, 'წილი ტერიტორიაში',", "legend(m, 'Share of territory',")],
    21: [("print(f'დახრილობა < {limit:>2}°: {solar_area(limit):6.1f} კმ²')", "print(f'slope < {limit:>2}°: {solar_area(limit):6.1f} km²')"),
         ("print('შენახულია:', 'solar_by_municipality.csv')", "print('Saved:', 'solar_by_municipality.csv')")],
}
