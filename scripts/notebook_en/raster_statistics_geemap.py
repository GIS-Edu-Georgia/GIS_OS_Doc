MD = {}
MD[0] = r'''
# Raster statistics with PyQGIS, visualised with geemap

On an elevation model of Georgia we answer:

1. Which elevations characterise the country: minimum, maximum, mean, median, quantiles?
2. What share of the territory falls in each elevation belt?
3. How do regions and municipalities differ from one another?

```mermaid
flowchart LR
    A[DEM raster] --> B[Band statistics]
    A --> C[Histogram]
    A --> D[Elevation belts]
    A --> E[Zonal statistics]
    P[Regions, municipalities] --> E
    D --> F[geemap map]
    E --> F
    E --> G[CSV report]
```

> **geemap and Google Earth Engine.** geemap was first made for Earth Engine, but its map also works with local data: with `ee_initialize=False` **you need no account or authorisation**.
'''
MD[1] = r'''
## Data sources

| Data | Source | Link |
|---|---|---|
| Elevation (DEM) | NASA SRTM, 1 arc-second (SRTMGL1), public domain | [NASA Earthdata](https://www.earthdata.nasa.gov/data/catalog/lpcloud-srtmgl1-003), [DOI](https://doi.org/10.5067/MEASURES/SRTM/SRTMGL1.003) |
| Region and municipality boundaries | © OpenStreetMap contributors ([ODbL](https://www.openstreetmap.org/copyright)), extract of 2026-10-13 | [Geofabrik: Georgia](https://download.geofabrik.de/europe/georgia.html) |
| Basemap | Esri World Shaded Relief (background only) | [ArcGIS service](https://server.arcgisonline.com/ArcGIS/rest/services/World_Shaded_Relief/MapServer) |

The boundaries are processed for teaching use: Abkhazia and Shida Kartli are integral parts of the territory of Georgia.

**Documentation:** [geemap](https://geemap.org), [PyQGIS Developer Cookbook](https://docs.qgis.org/latest/en/docs/pyqgis_developer_cookbook/), [Processing algorithms](https://docs.qgis.org/latest/en/docs/user_manual/processing_algs/).

**Installation:** [setting up Jupyter Notebook and the QGIS plugin](../installation/).
'''
MD[2] = r'''
## Preparing the environment

```bash
python3 -m venv --system-site-packages ~/qgis-jupyter
~/qgis-jupyter/bin/pip install jupyterlab geemap "numpy<2" "matplotlib-inline<0.2"
~/qgis-jupyter/bin/jupyter lab
```

The version limits are needed when the system QGIS uses an older NumPy and Matplotlib (e.g. Ubuntu 24.04): newer versions are not compatible with them. On Windows open the **OSGeo4W Shell** and run `python -m pip install jupyterlab geemap`.

The QGIS **Notebook** plugin does not show interactive maps, so `show_map()` opens an HTML file in your browser.
'''
MD[5] = r'''
## Data

We use the file from the [DEM notebook](../dem_slope_aspect_leafmap/): a DEM of Georgia with 250 m cells (**NASA SRTM**, public domain), plus regions and municipalities (OpenStreetMap, ODbL). The coordinate system is UTM 38N (EPSG:32638), so areas are calculated in metres.
'''
MD[7] = r'''
## 1. Band statistics

`bandStatistics()` calculates the basic measures in one call. `NoData` cells (outside the country border) are left out.
'''
MD[9] = r'''The same with a **Processing** algorithm, which produces an HTML report and a dictionary:'''
MD[11] = r'''
## 2. Median and quantiles (NumPy)

QGIS band statistics give no median. We read the raster as an array and compute it with NumPy. **NoData must be removed**, otherwise the result is meaningless.
'''
MD[13] = r'''
The mean is larger than the median: high-mountain cells stretch the distribution to the right.

## 3. Histogram
'''
MD[15] = r'''
## 4. Elevation belts

We split continuous elevation into classes (`native:reclassifybytable`) and calculate the area of each.
'''
MD[18] = r'''
## 5. Zonal statistics by region

`native:zonalstatisticsfb` summarises the cells under each polygon. `STATISTICS` codes: `0` count, `2` mean, `3` median, `4` standard deviation, `5` minimum, `6` maximum.

We have elevation data for the whole country, so Abkhazia and Shida Kartli are calculated like every other region.
'''
MD[20] = r'''
### Municipalities: elevation range

The range (max − min) shows how rugged the terrain of a municipality is.
'''
MD[22] = r'''
## 6. geemap map

We first draw the raster with QGIS symbology as an image in the web map system (EPSG:3857) and place it on the map with `ImageOverlay`.

As the basemap we use relief **without labels** (Esri World Shaded Relief); boundaries and names come from our own data.
'''
MD[24] = r'''### Map 1: elevation belts'''
MD[26] = r'''### Map 2: mean elevation by region'''
MD[28] = r'''
## 7. Automation: a CSV report

With the `utf-8-sig` encoding Excel opens non-Latin text correctly.
'''
MD[30] = r'''
## Exercises

**Main task:** calculate statistics of a raster and show it with `geemap`.

1. Calculate the same statistics for `dem_kazbegi_30m.tif` and compare with the country's figures.
2. Add a belt below 0 m. Where are such cells?
3. Build a slope raster (`gdal:slope`) and its zonal statistics by region.
4. Show the elevation range of municipalities on a map with `geojson()`.
5. Add the 90th percentile of each region to the CSV (`native:zonalstatisticsfb` does not have it: use `gdal.Warp` with a cutline and NumPy).

## Check yourself

<details>
<summary>Why must NoData be excluded from statistics?</summary>

NoData is an artificial number (-32768 here). If it enters the calculation, the mean, minimum and deviation come out completely wrong.

</details>

<details>
<summary>When is the median better than the mean?</summary>

When the distribution is skewed: a few very high values pull the mean up but hardly change the median.

</details>

<details>
<summary>What does zonal statistics do?</summary>

For each polygon it calculates statistics of the raster cells inside it and writes them to its attributes.

</details>

<details>
<summary>Why do we calculate area in a metric projection?</summary>

In geographic coordinates the cell size is in degrees and its real area changes with latitude.

</details>
'''
KEEP = {'თბილისი', 'აჭარა', 'გურია', 'იმერეთი', 'კახეთი', 'მცხეთა-მთიანეთი', 'რაჭა-ლეჩხუმი და ქვემო სვანეთი',
        'სამეგრელო-ზემო სვანეთი', 'სამცხე-ჯავახეთი', 'ქვემო ქართლი', 'შიდა ქართლი', 'აფხაზეთი',
        'აჭარის ავტონომიური რესპუბლიკა', 'აფხაზეთის ავტონომიური რესპუბლიკა'}
NAMES = '''# English names of regions and municipalities
NAMES = {'თბილისი': 'Tbilisi', 'აჭარა': 'Adjara', 'გურია': 'Guria', 'იმერეთი': 'Imereti', 'კახეთი': 'Kakheti',
         'მცხეთა-მთიანეთი': 'Mtskheta-Mtianeti', 'რაჭა-ლეჩხუმი და ქვემო სვანეთი': 'Racha-Lechkhumi and Kvemo Svaneti',
         'სამეგრელო-ზემო სვანეთი': 'Samegrelo-Zemo Svaneti', 'სამცხე-ჯავახეთი': 'Samtskhe-Javakheti',
         'ქვემო ქართლი': 'Kvemo Kartli', 'აჭარის ავტონომიური რესპუბლიკა': 'Adjara', 'აფხაზეთის ავტონომიური რესპუბლიკა': 'Abkhazia',
             'შიდა ქართლი': 'Shida Kartli', 'აფხაზეთი': 'Abkhazia'}
with open(DATA / 'geostat_population_2024.csv', encoding='utf-8') as f:
    NAMES.update({r['name']: r['name_en'] for r in csv.DictReader(f)})

'''
CODE = {
    6: [('# კმ²', '# km²'), ("print(f'{dem.width()} × {dem.height()} უჯრედი, ბენდი: {dem.bandCount()}, '", "print(f'{dem.width()} × {dem.height()} cells, bands: {dem.bandCount()}, '"),
        ("f'უჯრედის ფართობი {cell_area:.4f} კმ², {dem.crs().authid()}')", "f'cell area {cell_area:.4f} km², {dem.crs().authid()}')")],
    8: [("print(f'უჯრედები       : {s.elementCount:,}')", "print(f'Cells          : {s.elementCount:,}')"),
        ("print(f'მინიმუმი       : {s.minimumValue:,.0f} მ')", "print(f'Minimum        : {s.minimumValue:,.0f} m')"),
        ("print(f'მაქსიმუმი      : {s.maximumValue:,.0f} მ')", "print(f'Maximum        : {s.maximumValue:,.0f} m')"),
        ("print(f'საშუალო        : {s.mean:,.0f} მ')", "print(f'Mean           : {s.mean:,.0f} m')"),
        ("print(f'სტანდ. გადახრა : {s.stdDev:,.0f} მ')", "print(f'Std. deviation : {s.stdDev:,.0f} m')"),
        ("print(f'ფართობი        : {s.elementCount * cell_area:,.0f} კმ²')", "print(f'Area           : {s.elementCount * cell_area:,.0f} km²')")],
    12: [("print(f'საშუალო NoData-ს გარეშე : {values.mean():8,.0f} მ')", "print(f'Mean without NoData : {values.mean():8,.0f} m')"),
         ("print(f'საშუალო NoData-თი      : {raw.mean():8,.0f} მ   ← არასწორი')", "print(f'Mean with NoData    : {raw.mean():8,.0f} m   ← wrong')"),
         ("print(f'მედიანა                : {np.median(values):8,.0f} მ')", "print(f'Median              : {np.median(values):8,.0f} m')"),
         ("print(f'{q:>2}-პროცენტილი         : {np.percentile(values, q):8,.0f} მ')", "print(f'{q:>2}th percentile     : {np.percentile(values, q):8,.0f} m')")],
    14: [("print('გრაფიკი შენახულია:', path)", "print('Chart saved:', path)")],
    16: [("{1: '< 500 მ', 2: '500–1000 მ', 3: '1000–2000 მ', 4: '2000–3000 მ', 5: '≥ 3000 მ'}", "{1: '< 500 m', 2: '500–1000 m', 3: '1000–2000 m', 4: '2000–3000 m', 5: '≥ 3000 m'}"),
         ("კმ²{areas[value] / total:8.1%}')", "km²{areas[value] / total:8.1%}')")],
    19: [("def vector(name):\n", NAMES + "def vector(name):\n"),
         ("    return processing.run('native:reprojectlayer', {\n        'INPUT': layer, 'TARGET_CRS': 'EPSG:32638', 'OUTPUT': 'memory:'})['OUTPUT']",
          "    result = processing.run('native:reprojectlayer', {\n        'INPUT': layer, 'TARGET_CRS': 'EPSG:32638', 'OUTPUT': 'memory:'})['OUTPUT']\n"
          "    column = result.fields().indexOf('name')\n"
          "    result.dataProvider().changeAttributeValues(\n        {f.id(): {column: NAMES.get(f['name'], f['name'])} for f in result.getFeatures()})\n"
          "    return result"),
         ("print(f\"{'რეგიონი':34}{'კმ²':>8}{'მინ':>7}{'მედიანა':>9}{'საშ.':>7}{'მაქს':>7}{'σ':>6}\")", "print(f\"{'Region':34}{'km²':>8}{'min':>7}{'median':>9}{'mean':>7}{'max':>7}{'σ':>6}\")")],
    21: [("print('ყველაზე დანაწევრებული:')", "print('Most rugged:')"), ("print('ყველაზე ბრტყელი:')", "print('Flattest:')"),
         ("{f['z_max'] - f['z_min']:>7,.0f} მ\")\nprint('Flattest", "{f['z_max'] - f['z_min']:>7,.0f} m\")\nprint('Flattest"),
         ("    print(f\"  {f['name']:32}{f['z_max'] - f['z_min']:>7,.0f} მ\")", "    print(f\"  {f['name']:32}{f['z_max'] - f['z_min']:>7,.0f} m\")")],
    23: [('"""წარწერები პოლიგონის შიგნით."""', '"""Labels inside polygons."""'), ("name='წარწერები'", "name='Labels'"),
         ('# ნულოვანი ზომის ხატულა: DivIcon-ის თეთრი ჩარჩო არ ჩანს, ტექსტი ცენტრდება', '# zero-size icon: no white DivIcon box, and the text is centred'),
         ("name='რელიეფი (Esri)'", "name='Relief (Esri)'"), ("print('რუკა შენახულია:', path)", "print('Map saved:', path)")],
    25: [("'სარტყლები'", "'Belts'"), ("'რეგიონები'))", "'Regions'))"), ("legend(m, 'სიმაღლე',", "legend(m, 'Elevation',")],
    27: [("geojson(regions, 'საშუალო სიმაღლე',", "geojson(regions, 'Mean elevation',"),
         ("    for long, brief in ((' ავტონომიური რესპუბლიკა', ' ა/რ'), ('-ზემო ', '-<br>ზემო '), (' და ', ' და<br>'), ('-მთიანეთი', '-<br>მთიანეთი')):",
          "    for long, brief in (('-Zemo ', '-<br>Zemo '), (' and ', ' and<br>'), ('-Mtianeti', '-<br>Mtianeti')):"),
         ("{f['z_mean']:,.0f} მ\"))", "{f['z_mean']:,.0f} m\"))"),
         ("legend(m, 'საშუალო სიმაღლე', list(zip(PALETTE, ['< 800 მ', '800–1200 მ', '1200–1600 მ',", "legend(m, 'Mean elevation', list(zip(PALETTE, ['< 800 m', '800–1200 m', '1200–1600 m',"),
         ("'1600–2000 მ', '≥ 2000 მ'])))", "'1600–2000 m', '≥ 2000 m'])))")],
    29: [("print(f'{path.name}: {len(rows)} სტრიქონი')", "print(f'{path.name}: {len(rows)} rows')")],
}
