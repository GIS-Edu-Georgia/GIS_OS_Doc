# გზის ნომრები და მდინარეების სახელები მონაცემია (OSM), ამიტომ კოდში უცვლელად რჩება
KEEP = {'ს 1', 'ს 2', 'რიონი', 'მტკვარი', 'ალაზანი', 'იორი'}

MD = {}
MD[0] = r'''
# Merging vector features with PyQGIS, visualised with Folium

In OpenStreetMap one road or river is split into hundreds of short segments. In this notebook we answer:

1. Into how many pieces is the international road **S1** (`ს 1` in the data) split, and how do we join it?
2. What do the different methods do, and how do they differ?
3. What if there is a small **gap** between line ends?
4. How do we merge polygons (municipalities → regions) and their attributes?
5. How do we combine two layers into one?

| Method | What it does | Joins lines? |
|---|---|---|
| `native:collect` | gathers features into one multipart geometry | no |
| `native:dissolve` | merges by a field (GEOS union) | not always |
| `native:mergelines` / `mergeLines()` | stitches touching ends into long lines | yes |
| `native:snapgeometries` | snaps nearby vertices to each other | prepares for stitching |
| `native:aggregate` | groups and summarises attributes | depends on the parameter |
| `native:mergevectorlayers` | turns several **layers** into one | no |

```mermaid
flowchart LR
    A[Short segments] --> B{Do the ends match?}
    B -->|no| C[snapgeometries]
    B -->|yes| D[Group by field]
    C --> D
    D --> E[mergeLines]
    E --> F[Long lines]
    F --> G[Folium map]
```
'''
MD[1] = r'''
## Data sources

| Data | Source | Link |
|---|---|---|
| Population (municipalities, regions) | **Primary source: National Statistics Office of Georgia (Geostat)**, 2024 Population Census (14 Nov 2024) | [Table (XLSX)](https://www.geostat.ge/media/80611/2.-Population-of-Georgia-by-self-governed-units,-urban-rural-settlements-and-sex.xlsx), [final census results (PDF)](https://www.geostat.ge/media/78282/2024-Population-and-Agricultural-Census-of-Georgia-Finalized-results.pdf) |
| Boundaries, roads, rivers | © OpenStreetMap contributors ([ODbL](https://www.openstreetmap.org/copyright)), extract of 2026-10-13 | [Geofabrik: Georgia](https://download.geofabrik.de/europe/georgia.html) |
| Basemap | OpenStreetMap tiles (background only) | [openstreetmap.org](https://www.openstreetmap.org/) |

The boundaries are processed for teaching use: Abkhazia and Shida Kartli are integral parts of the territory of Georgia.

**Documentation:** [Folium](https://python-visualization.github.io/folium/), [PyQGIS Developer Cookbook](https://docs.qgis.org/latest/en/docs/pyqgis_developer_cookbook/), [Processing algorithms](https://docs.qgis.org/latest/en/docs/user_manual/processing_algs/).

**Installation:** [setting up Jupyter Notebook and the QGIS plugin](../installation/).
'''
MD[2] = r'''
## Preparing the environment

[![Binder](https://mybinder.org/badge_logo.svg)](https://mybinder.org/v2/gh/GIS-Edu-Georgia/GIS_OS_Doc/main?labpath=docs/Programming/PyQGIS/PyQGIS_topics/jupyter/merge_features_folium.en.ipynb) — in the browser, nothing to install.

Or on your own computer; pick one of these environments.

### a) Standalone JupyterLab (recommended)

```bash
python3 -m venv --system-site-packages ~/qgis-jupyter
~/qgis-jupyter/bin/pip install jupyterlab folium
~/qgis-jupyter/bin/jupyter lab
```

On Windows open the **OSGeo4W Shell** and run `python -m pip install jupyterlab folium`, then `python -m jupyterlab`.

### b) The QGIS Notebook plugin

`Plugins → Manage and Install Plugins → Notebook` (OpenGeos). folium must be installed into QGIS's Python.

The plugin panel cannot display a map (text only), so `show_map()` saves it as an HTML file and opens it in your browser. In Folium's HTML the tooltips and the layer switcher work too.
'''
MD[5] = r'''
## Data

| Layer / file | Contents | Source |
|---|---|---|
| `roads` | `motorway`, `trunk`, `primary`, `secondary`; fields `name`, `ref` | OpenStreetMap |
| `rivers` | rivers (`waterway=river`) | OpenStreetMap |
| `municipalities` | 64 municipalities with Geostat data; field `region` | OpenStreetMap |
| `regions` | the regions of Georgia with their full territory, including Abkhazia | OpenStreetMap |
| `geostat_population_2024.csv` | population by municipality | Geostat, 2024 |
| `geostat_regions_2024.csv` | population by region | Geostat, 2024 |

Road numbers and river names are stored in Georgian, as in OpenStreetMap.
© OpenStreetMap contributors (ODbL). The Geostat census does not cover the occupied territories (Abkhazia and part of Shida Kartli); they are part of Georgia and are shown on the maps.
'''
MD[7] = r'''
## Folium: map helper functions

Folium builds a Leaflet map from Python. The map is ordinary HTML, so tooltips work without Python.

- `to_geojson()` turns a layer into GeoJSON (WGS 84);
- `add_lines()` adds a line layer; `random_colors=True` gives each part its own colour;
- `show_map()` shows the map in Jupyter, or opens it in a browser from QGIS.
'''
MD[9] = r'''
## 1. The problem: one road, hundreds of segments

The `ref` field holds the road number. Let us select **S1** and count.
'''
MD[11] = r'''Each segment has its own colour on the map (zoom in to see them).'''
MD[13] = r'''
## 2. Four methods and how they differ

We merge the same data in four ways and compare how many features and how many **parts** we get.
'''
MD[15] = r'''
- `collect` only "puts things in one box": one feature, just as many parts.
- `dissolve` unions the geometries, but stitching segments is not its job.
- `mergelines` stitches touching ends.

**Why not one single line?** A line cannot be stitched where three or more segments meet (a fork), or where the road has two separate carriageways. Because of the two carriageways the total length is also larger than the real route.
'''
MD[17] = r'''
### All roads at once: grouping by `ref`

`native:collect` groups by number, then `native:mergelines` stitches each group separately. Roads without a number are removed first, otherwise they would all form one group.
'''
MD[19] = r'''
## 3. Gaps: what if the ends do not match?

In hand-digitised data the ends are often a few metres apart. First a small example: two lines 20 m apart.
'''
MD[21] = r'''The tolerance must be larger than the gap, but not so large that different features get glued together. Now on real data: the **Rioni** river.'''
MD[23] = r'''### All rivers by name'''
MD[25] = r'''
> Several **different** rivers may share one name. Grouping by name puts them together; for precise analysis a unique identifier is better. Lengths are measured only inside the outline of Georgia.
'''
MD[26] = r'''
## 4. Merging attributes: `native:aggregate`

When joining geometries we also need to summarise attributes. In `aggregate` each output field has an expression (`input`) and a summary method (`aggregate`).
'''
MD[28] = r'''
## 5. Merging polygons: municipalities → regions

First we join the Geostat table, then we add up by region with `aggregate` and compare with Geostat's regional table. The figures for Shida Kartli and Mtskheta-Mtianeti do not include the population of the occupied parts.
'''
MD[31] = r'''
## 6. Combining layers: `native:mergevectorlayers`

So far we merged features of one layer. Now we put **two layers** together. Fields that exist in only one layer are `NULL` for the features of the other; the fields `layer` and `path` are added.
'''
MD[33] = r'''## Saving the result'''
MD[35] = r'''
## Exercises

**Main task:** merge a line feature that is split into segments.

1. Merge road `ს 2` (S2) and compare the number of parts before and after.
2. Pick another river and try tolerances of 0, 10 and 100 m. What changed?
3. Use `native:aggregate` to total road length by `fclass`.
4. Merge the regions of eastern Georgia into one polygon and show it on a Folium map.
5. Combine `trunk` and `primary` roads with `native:mergevectorlayers`, then stitch them by `ref`.

## Check yourself

<details>
<summary>What is the difference between native:collect and native:mergelines?</summary>

`collect` gathers features into one multipart geometry and leaves the parts unchanged. `mergelines` stitches touching ends into one line.

</details>

<details>
<summary>Why can a stitched road still consist of several parts?</summary>

At a fork a line cannot continue unambiguously; gaps and separate carriageways get in the way too.

</details>

<details>
<summary>What does the TOLERANCE of snapgeometries do?</summary>

It sets the distance within which vertices are snapped together. A value that is too large distorts the geometry.

</details>

<details>
<summary>What is the difference between mergevectorlayers and dissolve?</summary>

The first stacks layers together and leaves the features unchanged; the second unions the geometries of features in one layer.

</details>
'''

REGION_EN = ("{'თბილისი': 'Tbilisi', 'აჭარა': 'Adjara', 'გურია': 'Guria', 'იმერეთი': 'Imereti', 'კახეთი': 'Kakheti',\n"
             "             'მცხეთა-მთიანეთი': 'Mtskheta-Mtianeti', 'რაჭა-ლეჩხუმი და ქვემო სვანეთი': 'Racha-Lechkhumi and Kvemo Svaneti',\n"
             "             'სამეგრელო-ზემო სვანეთი': 'Samegrelo-Zemo Svaneti', 'სამცხე-ჯავახეთი': 'Samtskhe-Javakheti',\n"
             "             'ქვემო ქართლი': 'Kvemo Kartli', 'შიდა ქართლი': 'Shida Kartli', 'აფხაზეთი': 'Abkhazia'}")
KEEP |= {'თბილისი', 'აჭარა', 'გურია', 'იმერეთი', 'კახეთი', 'მცხეთა-მთიანეთი', 'რაჭა-ლეჩხუმი და ქვემო სვანეთი',
         'სამეგრელო-ზემო სვანეთი', 'სამცხე-ჯავახეთი', 'ქვემო ქართლი', 'შიდა ქართლი', 'აფხაზეთი'}

CODE = {
    6: [('# სიგრძეებისა და მანძილებისთვის ყველაფერი მეტრულ სისტემაში გადაგვაქვს', '# move everything to a metric system for lengths and distances'),
        ('"""რამდენი ცალკეული ხაზისგან შედგება შრე."""', '"""How many separate lines the layer consists of."""'),
        ("(roads, 'გზები'), (rivers, 'მდინარეები')", "(roads, 'Roads'), (rivers, 'Rivers')"),
        ("print(f'{title:12} ობიექტი {layer.featureCount():6}  სიგრძე {km(layer):8,.0f} კმ')", "print(f'{title:12} features {layer.featureCount():6}  length {km(layer):8,.0f} km')")],
    8: [('"""tolerance — გამარტივება მეტრებში (მხოლოდ საჩვენებლად); explode — ნაწილები ცალ-ცალკე."""', '"""tolerance — simplification in metres (display only); explode — parts separately."""'),
        ('# QGIS-ის NULL JSON-ში ვერ გადავა', '# QGIS NULL cannot go into JSON')],
    10: [("print(f'ობიექტი: {s1.featureCount()}')", "print(f'Features: {s1.featureCount()}')"),
         ("print(f'ჯამური სიგრძე: {km(s1):,.0f} კმ')", "print(f'Total length: {km(s1):,.0f} km')"),
         ("print(f'ტიპური (მედიანური) მონაკვეთი: {lengths[len(lengths) // 2]:,.0f} მ')", "print(f'Typical (median) segment: {lengths[len(lengths) // 2]:,.0f} m')")],
    12: [("'ს 1: საწყისი მონაკვეთები'", "'S1: original segments'")],
    14: [('# იგივე გეომეტრიის მეთოდით: ჯერ ვაგროვებთ, შემდეგ ვკრავთ', '# the same with a geometry method: collect first, then stitch'),
         ("print(f\"{'ხერხი':22}{'ობიექტი':>9}{'ნაწილი':>9}{'კმ':>9}\")", "print(f\"{'Method':22}{'Features':>9}{'Parts':>9}{'km':>9}\")"),
         ("('საწყისი', s1)", "('original', s1)")],
    16: [("'ს 1: შეკრული'", "'S1: stitched'")],
    18: [("print(f'მონაკვეთი {numbered.featureCount():,} → გზა {network.featureCount()} (ნაწილი {parts(network):,})')", "print(f'{numbered.featureCount():,} segments → {network.featureCount()} roads ({parts(network):,} parts)')"),
         ('{f.geometry().length()/1000:7,.0f} კმ")', '{f.geometry().length()/1000:7,.0f} km")')],
    20: [('# BEHAVIOR=0: წვეროები მიეკრას, საჭიროებისას ახალი წვეროც დაემატოს', '# BEHAVIOR=0: snap vertices, adding a new vertex where needed'),
         ("print(f'tolerance={tolerance:>2} მ  →  ნაწილი: {parts(snap_and_merge(demo, tolerance))}')", "print(f'tolerance={tolerance:>2} m  →  parts: {parts(snap_and_merge(demo, tolerance))}')")],
    22: [("print(f'საწყისი: ობიექტი {rioni.featureCount()}, სიგრძე {km(rioni):,.0f} კმ')", "print(f'Original: {rioni.featureCount()} features, length {km(rioni):,.0f} km')"),
         ("print(f'tolerance={tolerance:>2} მ  →  ნაწილი {parts(result):>2}, სიგრძე {km(result):,.1f} კმ')", "print(f'tolerance={tolerance:>2} m  →  parts {parts(result):>2}, length {km(result):,.1f} km')"),
         ("'რიონი: შეკრული'", "'Rioni: stitched'")],
    24: [("print(f'მონაკვეთი {named.featureCount():,} → მდინარე {by_name.featureCount()}')", "print(f'{named.featureCount():,} segments → {by_name.featureCount()} rivers')"),
         ('{f.geometry().length()/1000:6,.0f} კმ")', '{f.geometry().length()/1000:6,.0f} km")')],
    27: [("print(f\"  {f['ref']:8} მონაკვეთი {f['segments']:>5}  სიგრძე {f['length_km']:7,.0f} კმ\")", "print(f\"  {f['ref']:8} segments {f['segments']:>5}  length {f['length_km']:7,.0f} km\")")],
    29: [("population = {row['name']: int(row['total'])", "population = {row['name']: int(row['total'])"),
         ("with open(DATA / 'geostat_regions_2024.csv', encoding='utf-8') as f:\n    official = {row['region']: int(row['total']) for row in csv.DictReader(f)}",
          "# English region names\nREGION_EN = " + REGION_EN + "\n"
          "with open(DATA / 'geostat_regions_2024.csv', encoding='utf-8') as f:\n    official = {REGION_EN[row['region']]: int(row['total']) for row in csv.DictReader(f)}"),
         ("print(f\"{'რეგიონი':34}{'ერთეული':>8}{'ჩვენი ჯამი':>13}{'საქსტატი':>11}\")", "print(f\"{'Region':34}{'Units':>8}{'Our total':>13}{'Geostat':>11}\")"),
         ("for f in sorted(regions.getFeatures(), key=lambda f: f['total'], reverse=True):\n    ok",
          "column = regions.fields().indexOf('region')\nregions.dataProvider().changeAttributeValues(\n    {f.id(): {column: REGION_EN[f['region']]} for f in regions.getFeatures()})\n\n"
          "for f in sorted(regions.getFeatures(), key=lambda f: f['total'], reverse=True):\n    ok")],
    30: [('# რუკაზე რეგიონების ოფიციალურ საზღვრებს ვიღებთ: მუნიციპალიტეტებიდან აგებულ პოლიგონში', '# for the map we take the official region boundaries: a polygon built from municipalities'),
         ('# ოკუპირებული ტერიტორია ხვრელად დარჩებოდა. ჯამებს სახელით ვუერთებთ.', '# would leave the occupied territory as a hole. The totals are joined by name.'),
         ("for feature in data['features']:\n", "for feature in data['features']:\n    feature['properties']['region'] = REGION_EN[feature['properties']['region']]\n"),
         ("'მონაცემი არ არის',\n        count", "'No data',\n        count"),
         ('# თბილისი სხვებზე ბევრად დიდია, ამიტომ ფერების კლასებს ხელით ვირჩევთ', '# Tbilisi is far larger than the rest, so we choose the colour classes by hand'),
         ("['< 100 ათასი', '100 – 250 ათასი', '250 – 350 ათასი', '350 – 600 ათასი', '≥ 600 ათასი']", "['< 100k', '100k – 250k', '250k – 350k', '350k – 600k', '≥ 600k']"),
         ('# მონაცემი არ არის', '# no data'),
         ("name='რეგიონები'", "name='Regions'"),
         ("aliases=['რეგიონი', 'მოსახლეობა', 'მუნიციპალიტეტები']", "aliases=['Region', 'Population', 'Municipalities']"),
         ("LABELS + ['მონაცემი არ არის']", "LABELS + ['No data']"),
         ('<b>მოსახლეობა (2024)</b>', '<b>Population (2024)</b>')],
    32: [("print('ველები:', [f.name() for f in both.fields()])", "print('Fields:', [f.name() for f in both.fields()])"),
         ("'ავტომაგისტრალი'", "'Motorway'"), ("'დიდი მდინარეები'", "'Major rivers'")],
    34: [("'რეგიონები', 'ogr'", "'Regions', 'ogr'")],
}
