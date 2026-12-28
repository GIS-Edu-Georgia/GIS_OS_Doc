KEEP = {'თელავის მუნიციპალიტეტი'}

MD = {}
MD[0] = r'''
# Buffer, Dissolve and Clip with PyQGIS, visualised with ipyleaflet

In this notebook we answer concrete questions about Georgia using real data:

1. Where is the population densest? (Geostat 2024 census)
2. What share of each municipality lies within 5 km of a main road?
3. How do you build a protective strip along a river and cut it out of a polygon?
4. Where do many rural residents live far from a hospital?

All geometry operations are done with **PyQGIS**; the maps are drawn with **ipyleaflet**.

| Operation | What it does | PyQGIS |
|---|---|---|
| Buffer | a zone at a given distance around a feature | `geometry.buffer()`, `native:buffer` |
| Dissolve | merges overlapping or neighbouring geometries | `native:dissolve`, `unaryUnion()` |
| Clip | keeps only the part inside a mask | `native:clip`, `intersection()` |
| Difference | subtracts one polygon from another | `native:difference`, `difference()` |

```mermaid
flowchart LR
    A[Lines or points] --> B[Buffer in metres]
    B --> C[Dissolve]
    C --> D{What do we need?}
    D -->|inside the zone| E[Clip / intersection]
    D -->|outside the zone| F[Difference]
    E --> G[Share of area]
    F --> G
    G --> H[ipyleaflet map]
```
'''
MD[1] = r'''
## Data sources

| Data | Source | Link |
|---|---|---|
| Population (municipalities, regions) | **Primary source: National Statistics Office of Georgia (Geostat)**, 2024 Population Census (14 Nov 2024) | [Table (XLSX)](https://www.geostat.ge/media/80611/2.-Population-of-Georgia-by-self-governed-units,-urban-rural-settlements-and-sex.xlsx), [final census results (PDF)](https://www.geostat.ge/media/78282/2024-Population-and-Agricultural-Census-of-Georgia-Finalized-results.pdf) |
| Boundaries, roads, rivers, hospitals | © OpenStreetMap contributors ([ODbL](https://www.openstreetmap.org/copyright)), extract of 2026-10-13 | [Geofabrik: Georgia](https://download.geofabrik.de/europe/georgia.html) |
| Basemap | OpenStreetMap tiles (background only) | [openstreetmap.org](https://www.openstreetmap.org/) |

The boundaries are processed for teaching use: Abkhazia and Shida Kartli are integral parts of the territory of Georgia.

**Documentation:** [ipyleaflet](https://ipyleaflet.readthedocs.io), [PyQGIS Developer Cookbook](https://docs.qgis.org/latest/en/docs/pyqgis_developer_cookbook/), [Processing algorithms](https://docs.qgis.org/latest/en/docs/user_manual/processing_algs/).

**Installation:** [setting up Jupyter Notebook and the QGIS plugin](../installation/).
'''
MD[2] = r'''
## Preparing the environment

[![Binder](https://mybinder.org/badge_logo.svg)](https://mybinder.org/v2/gh/GIS-Edu-Georgia/GIS_OS_Doc/main?labpath=docs/Programming/PyQGIS/PyQGIS_topics/jupyter/buffer_dissolve_clip_ipyleaflet.en.ipynb) — in the browser, nothing to install.

Or on your own computer; pick one of these environments.

### a) Standalone JupyterLab (recommended)

A virtual environment that can see QGIS's Python (Linux):

```bash
python3 -m venv --system-site-packages ~/qgis-jupyter
~/qgis-jupyter/bin/pip install jupyterlab ipyleaflet
~/qgis-jupyter/bin/jupyter lab
```

On Windows open the **OSGeo4W Shell** and run `python -m pip install jupyterlab ipyleaflet`, then `python -m jupyterlab`.

### b) The QGIS Notebook plugin

`Plugins → Manage and Install Plugins → Notebook` (OpenGeos). ipyleaflet must be installed into QGIS's Python (Windows: OSGeo4W Shell, `python -m pip install ipyleaflet`).

The plugin panel **cannot display** an interactive map (text only). That is why the `show_map()` function below saves the map as an HTML file and opens it in your browser. In that HTML you can zoom and toggle layers, but the hover information does not work (it needs a live Jupyter session).
'''
MD[5] = r'''
## Data

| Layer | Contents | Source |
|---|---|---|
| `municipalities` | 64 municipalities with Geostat data (Tbilisi as one unit) | OpenStreetMap |
| `regions` | the regions of Georgia with their full territory, including Abkhazia | OpenStreetMap |
| `no_data` | territory without Geostat data (grey on the maps) | OpenStreetMap |
| `roads` | `motorway`, `trunk`, `primary` roads | OpenStreetMap |
| `rivers` | rivers (`waterway=river`) | OpenStreetMap |
| `hospitals` | hospitals | OpenStreetMap |
| `geostat_population_2024.csv` | population: total, urban, rural | Geostat, 2024 census |

The Geostat census does not cover the **occupied territories** (Abkhazia and part of Shida Kartli). They are part of Georgia and are shown on the maps, marked as having no data.
© OpenStreetMap contributors (ODbL).
'''
MD[7] = r'''
## Why we need a metric coordinate system

The data are in **EPSG:4326**, where the unit is the degree. A buffer of `5000` would mean 5000 degrees.
So before calculating we reproject the layers to **UTM 38N (EPSG:32638)** and go back to 4326 for the maps.
'''
MD[9] = r'''
## Joining the Geostat table

The table and the map share one field: the municipality name `name` (in Georgian). We read the table into a dictionary and then fill new fields.
'''
MD[11] = r'''
Mismatched names are the most common mistake in such a join. Check that every record found its pair. Afterwards we switch the names to English (`name_en`) for the printouts and maps.
'''
MD[13] = r'''
## ipyleaflet: map helper functions

ipyleaflet expects GeoJSON in WGS 84. Three small functions:

- `to_geojson()` turns a layer into a GeoJSON dictionary (it simplifies the shapes so the map stays light);
- `choropleth()` colours polygons by a numeric field;
- `show_map()` shows the map below the cell in Jupyter, or opens an HTML file from QGIS.
'''
MD[15] = r'''### Map 1 — population density (Geostat 2024)'''
MD[17] = r'''
## 1. Buffer: one feature and a whole layer

`geometry.buffer(distance, segments)`: `distance` is in metres (because the layer is in UTM), `segments` is the number of segments per quarter circle.
'''
MD[19] = r'''We also control the shape of the ends: `Qgis.EndCapStyle.Round` (default), `Flat`, `Square`.'''
MD[21] = r'''
### Processing: buffering a whole layer, and Dissolve

`native:buffer` processes a whole layer with one call. The `DISSOLVE` parameter:

- `False` — every line has its own zone and the zones **overlap**, so the sum of their areas is wrong;
- `True` — the zones are **merged** into one geometry.
'''
MD[23] = r'''
The first number is even larger than the area of Georgia: the same ground was counted many times. **Always dissolve before measuring area.**

## 2. Dissolve: three ways

1. `native:dissolve` — on a layer, optionally by a field;
2. `QgsGeometry.unaryUnion()` — on a list of geometries;
3. `DISSOLVE=True` — inside the buffer (above).
'''
MD[25] = r'''
`FIELD=['fclass']` means: merge features with the same value. An empty `FIELD=[]` turns everything into one feature.

## 3. Cutting: Clip and intersection

The buffer also extends beyond the border. **Clip** keeps only the part inside the mask. Here the mask is all regions together, that is, the whole country.
'''
MD[27] = r'''### Map 2 — the 5 km zone around main roads'''
MD[29] = r'''
### The share in each municipality

"Main road" here means only the `motorway`, `trunk` and `primary` classes, so 0% means that no such road passes within 5 km of the municipality (local roads do exist).

Here the geometry counterpart of `clip`, `intersection()`, is handy: we intersect each polygon with the zone.
'''
MD[32] = r'''
## 4. A protective strip along rivers: Clip and Difference

Let us pick one municipality and build a 500 m strip around its rivers. Then we **cut** that strip out of the polygon.

> 500 m is a teaching value. In a real project take the width of a protective strip from the legislation.
'''
MD[35] = r'''
## 5. 10 km from a hospital: where are the gaps?

We combine all three operations: **buffer → dissolve → clip**, and compare the result with Geostat's rural population.
'''
MD[37] = r'''
> **How to read the result**
>
> - a buffer measures **straight-line** distance; by road it is longer, especially in the mountains;
> - the estimate assumes rural residents are spread evenly over the territory;
> - not every hospital may be mapped in OSM.
>
> This is a teaching estimate, not a planning conclusion.
'''
MD[39] = r'''
## Saving the result

A layer saved to GeoPackage opens directly in QGIS.
'''
MD[41] = r'''
## Exercises

**Main task:** build a buffer around a line feature, dissolve it and clip it with a polygon.

1. Change `BUF` to 2 km and 10 km. How does the covered share of the country change?
2. Repeat part 4 for a municipality of your choice with a 300 m strip.
3. In part 3 use rivers instead of roads and find the municipality with the largest share of territory within 1 km of a river.
4. Build rings around hospitals (5, 10, 20 km) with `native:multiringconstantbuffer` or `difference()`.
5. From the Geostat table calculate the urban share and draw a new choropleth map (the CSV has an `urban` field).

## Check yourself

<details>
<summary>Why can't we build a 500-metre buffer on an EPSG:4326 layer?</summary>

The unit of that system is the degree. The layer must first be reprojected to a metric system (e.g. EPSG:32638).

</details>

<details>
<summary>What does DISSOLVE=True change?</summary>

Overlapping zones are merged into one geometry, so no area is counted twice.

</details>

<details>
<summary>What is the difference between Clip and Difference?</summary>

Clip keeps the part **inside** the mask, Difference keeps what is **outside** it.

</details>

<details>
<summary>What is the difference between native:clip and native:intersection?</summary>

`clip` keeps only the attributes of the input layer, `intersection` keeps those of both layers.

</details>

<details>
<summary>Why doesn't the QGIS Notebook plugin show an ipyleaflet map?</summary>

The panel only draws text output; interactive widgets need a browser environment.

</details>
'''

SAVE_HOVER = 'Hover over a municipality'
CODE = {
    8: [("print(f'ქვეყნის ფართობი         : {total_km2(regions_m):,.0f} კმ²')", "print(f'Area of the country : {total_km2(regions_m):,.0f} km²')"),
        ("print(f'საიდანაც მონაცემი გვაქვს: {total_km2(mun):,.0f} კმ²')", "print(f'of which with data  : {total_km2(mun):,.0f} km²')")],
    10: [('"""func(feature) -> {ველი: მნიშვნელობა} ყველა ობიექტისთვის."""', '"""func(feature) -> {field: value} for every feature."""'),
         ("print(f\"{f['name']:32} {f['total']:>10,.0f}  {f['density']:>8,.1f} კაცი/კმ²\")",
          "print(f\"{stat[f['name']]['name_en']:20} {f['total']:>10,.0f}  {f['density']:>8,.1f} people/km²\")")],
    12: [("print('ცხრილში, მაგრამ რუკაზე არა:', set(stat) - names)", "print('In the table but not on the map:', set(stat) - names)"),
         ("print('რუკაზე, მაგრამ ცხრილში არა:', names - set(stat))", "print('On the map but not in the table:', names - set(stat))"),
         ("print(f\"ჯამური მოსახლეობა: {sum(f['total'] for f in mun.getFeatures()):,.0f}\")",
          "print(f\"Total population: {sum(f['total'] for f in mun.getFeatures()):,.0f}\")\n\n"
          "# English names for the printouts and maps below\n"
          "set_values(mun, lambda f: {'name': stat[f['name']]['name_en'] if f['name'] in stat else f['name']})")],
    14: [('"""tolerance — გამარტივება მეტრებში (მხოლოდ საჩვენებლად)."""', '"""tolerance — simplification in metres (for display only)."""'),
         ('# QGIS-ის NULL JSON-ში ვერ გადავა, ამიტომ None-ად ვაქცევთ', '# QGIS NULL cannot go into JSON, so turn it into None'),
         ('"""breaks — 4 ზღვარი; კლასები ხუთია."""', '"""breaks — 4 limits; five classes."""'),
         ('# ტერიტორია მონაცემის გარეშე: ნაცრისფერი, რომ რუკა სრული იყოს', '# territory without data: grey, so the map stays complete'),
         ("name='მონაცემი არ არის'", "name='No data'"),
         ("HTML('მიიტანე კურსორი მუნიციპალიტეტზე')", "HTML('Hover over a municipality')"),
         ('# LegendControl-ის ნაცვლად საკუთარი HTML: კლასების რიგი ყველგან შენარჩუნდება', '# own HTML instead of LegendControl: the class order is kept everywhere'),
         ("labels + ['მონაცემი არ არის']", "labels + ['No data']")],
    16: [("'სიმჭიდროვე', 'კაცი/კმ²'", "'Density', 'people/km²'")],
    18: [("print(f'segments={segments:>2}  ფართობი={buf.area()/1e6:7.3f} კმ²  '", "print(f'segments={segments:>2}  area={buf.area()/1e6:7.3f} km²  '"),
         ("f'წვეროები={sum(1 for _ in buf.vertices())}')", "f'vertices={sum(1 for _ in buf.vertices())}')"),
         ("print(f\"გზის მონაკვეთი: {road['name']}, სიგრძე {geom.length()/1000:.1f} კმ\")", "print(f\"Road segment: {road['name']}, length {geom.length()/1000:.1f} km\")")],
    20: [("print(f'{cap.name:7} {buf.area()/1e6:.3f} კმ²')", "print(f'{cap.name:7} {buf.area()/1e6:.3f} km²')")],
    22: [('# 5 კმ', '# 5 km'),
         ("print(f'Dissolve=False: {separate.featureCount():5} ობიექტი, ფართობების ჯამი {total_km2(separate):10,.0f} კმ²')",
          "print(f'Dissolve=False: {separate.featureCount():5} features, sum of areas {total_km2(separate):10,.0f} km²')"),
         ("print(f'Dissolve=True : {merged.featureCount():5} ობიექტი, ფართობი          {total_km2(merged):10,.0f} კმ²')",
          "print(f'Dissolve=True : {merged.featureCount():5} features, area         {total_km2(merged):10,.0f} km²')")],
    24: [("print(f\"{f['fclass']:10} {f.geometry().length()/1000:8,.0f} კმ\")", "print(f\"{f['fclass']:10} {f.geometry().length()/1000:8,.0f} km\")"),
         ("print(f'unaryUnion-ის ფართობი: {union.area()/1e6:,.0f} კმ²')", "print(f'Area of unaryUnion: {union.area()/1e6:,.0f} km²')")],
    26: [("print(f'ბუფერი საზღვრამდე : {total_km2(merged):8,.0f} კმ²')", "print(f'Buffer before clip : {total_km2(merged):8,.0f} km²')"),
         ("print(f'ამოჭრის შემდეგ    : {total_km2(zone):8,.0f} კმ²')", "print(f'After the clip     : {total_km2(zone):8,.0f} km²')"),
         ("print(f'ქვეყნის წილი       : {total_km2(zone)/total_km2(country):.1%}')", "print(f'Share of country   : {total_km2(zone)/total_km2(country):.1%}')")],
    28: [("'ქვეყანა'", "'Country'"), ("'გზიდან 5 კმ'", "'5 km from a road'"), ("'გზები'", "'Roads'")],
    30: [("print('გზიდან ყველაზე მოშორებული:')", "print('Farthest from a main road:')"),
         ("მოსახლეობა {f['total']:>8,.0f}", "population {f['total']:>8,.0f}")],
    31: [("'გზიდან 5 კმ-ში'", "'Within 5 km of a road'")],
    33: [("NAME = 'თელავის მუნიციპალიტეტი'", "NAME = 'Telavi'"),
         ('# ჯერ მდინარეები ამოვჭრათ (სწრაფია), შემდეგ ავაგოთ ბუფერი და ისევ ამოვჭრათ', '# clip the rivers first (fast), then buffer and clip again'),
         ("print(f'მუნიციპალიტეტი : {a:8.1f} კმ²')", "print(f'Municipality     : {a:8.1f} km²')"),
         ("print(f'დამცავი ზოლი   : {b:8.1f} კმ²  ({b/a:.1%})')", "print(f'Protective strip : {b:8.1f} km²  ({b/a:.1%})')"),
         ("print(f'დანარჩენი      : {c:8.1f} კმ²')", "print(f'The rest         : {c:8.1f} km²')"),
         ("print(f'შემოწმება      : ზოლი + დანარჩენი = {b + c:.1f}')", "print(f'Check            : strip + rest = {b + c:.1f}')")],
    34: [("'დანარჩენი ტერიტორია'", "'Rest of the territory'"), ("'დამცავი ზოლი 500 მ'", "'500 m protective strip'"), ("'მდინარეები'", "'Rivers'")],
    36: [('# უხეში შეფასება: სოფლის მოსახლეობა x დაუფარავი ფართობის წილი', '# rough estimate: rural population x share of uncovered area'),
         ("print(f\"{'მუნიციპალიტეტი':32}{'სოფლად':>10}{'დაფარვა':>10}{'შეფასება':>11}\")", "print(f\"{'Municipality':32}{'Rural':>10}{'Coverage':>10}{'Estimate':>11}\")")],
    38: [("'საავადმყოფოდან 10 კმ-ში'", "'Within 10 km of a hospital'"), ("'10 კმ ზონა'", "'10 km zone'"), ("name='საავადმყოფოები'", "name='Hospitals'")],
    40: [("'სტატისტიკა'", "'Statistics'")],
}
