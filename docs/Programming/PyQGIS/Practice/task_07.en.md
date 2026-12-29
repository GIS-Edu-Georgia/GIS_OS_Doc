# 📝 Assignment 7

**Required topics:** [Vector geoprocessing](../PyQGIS_topics/PyQGIS_Vector_Processing.md), [Attribute calculations](../PyQGIS_topics/PyQGIS_Calc_Attrib_Expressions.md), [Map layout](../PyQGIS_topics/PyQGIS_Layout.md)

**Data:** municipalities, regions and hospitals (© OpenStreetMap contributors, ODbL); population from the 2024 census ([Geostat](https://www.geostat.ge/)).

**Files to download:**

- [`topic06_data.zip`](../sample_data/topic_06/topic06_data.zip){ download }: `topic06.gpkg` and `geostat_population_2024.csv`. Extract into the `data` subfolder of your working folder.

In the solutions `base` is your working folder ([common helper code](index.md#solutions)). The steps depend on each other, so run them in order in the same console.

---

## Part 1 (folder: `part_1`)

1. Reproject the municipalities to EPSG:32638 and join the population table (`total`) on the `name` field. Check that no municipality is left without data.
2. Count the hospitals in each municipality and calculate the fields `area_km2`, `density` (people/km²) and `per10k` (hospitals per 10,000 people).
3. Save the result to `municipalities_stats.gpkg` and a table sorted by `per10k` to `hospitals.csv`. Print the first five in the console.

??? success "Solution 1.1"
    ```python
    from pathlib import Path

    gpkg = base + '/data/topic06.gpkg'
    utm = QgsCoordinateReferenceSystem('EPSG:32638')

    muni = processing.run('native:reprojectlayer', {
        'INPUT': gpkg + '|layername=municipalities', 'TARGET_CRS': utm,
        'OUTPUT': 'memory:'})['OUTPUT']

    csv_uri = Path(base + '/data/geostat_population_2024.csv').as_uri()
    pop = QgsVectorLayer(csv_uri + '?type=csv&geomType=none&detectTypes=yes&encoding=UTF-8',
                         'population', 'delimitedtext')
    print(muni.featureCount(), pop.featureCount())

    joined = processing.run('native:joinattributestable', {
        'INPUT': muni, 'FIELD': 'name', 'INPUT_2': pop, 'FIELD_2': 'name',
        'FIELDS_TO_COPY': ['total'], 'METHOD': 1, 'DISCARD_NONMATCHING': False,
        'OUTPUT': 'memory:'})
    print('without population:', joined['UNJOINABLE_COUNT'])
    ```

??? success "Solution 1.2"
    ```python
    hosp = processing.run('native:reprojectlayer', {
        'INPUT': gpkg + '|layername=hospitals', 'TARGET_CRS': utm,
        'OUTPUT': 'memory:'})['OUTPUT']

    counted = processing.run('native:countpointsinpolygon', {
        'POLYGONS': joined['OUTPUT'], 'POINTS': hosp, 'FIELD': 'hosp',
        'OUTPUT': 'memory:'})['OUTPUT']

    def add_field(layer, name, formula):
        return processing.run('native:fieldcalculator', {
            'INPUT': layer, 'FIELD_NAME': name, 'FIELD_TYPE': 0,
            'FIELD_LENGTH': 12, 'FIELD_PRECISION': 2, 'FORMULA': formula,
            'OUTPUT': 'memory:'})['OUTPUT']

    stats = add_field(counted, 'area_km2', 'area($geometry) / 1000000')
    stats = add_field(stats, 'density', '"total" / "area_km2"')
    stats = add_field(stats, 'per10k', '"hosp" / "total" * 10000')
    ```

??? success "Solution 1.3"
    ```python
    import csv, os
    os.makedirs(base + '/part_1', exist_ok=True)

    processing.run('native:savefeatures', {
        'INPUT': stats, 'OUTPUT': base + '/part_1/municipalities_stats.gpkg'})

    rows = sorted(stats.getFeatures(), key=lambda f: f['per10k'], reverse=True)
    with open(base + '/part_1/hospitals.csv', 'w', newline='', encoding='utf-8-sig') as f:
        writer = csv.writer(f)
        writer.writerow(['name', 'population', 'hospitals', 'per_10000'])
        for feature in rows:
            writer.writerow([feature['name'], feature['total'], int(feature['hosp']), feature['per10k']])

    for feature in rows[:5]:
        print(feature['name'], feature['per10k'])
    ```
    > A high `per10k` can simply come from a small population. Keep that in mind when drawing conclusions.

---

## Part 2 (folder: `part_2`)

1. Build a graduated symbology with 5 classes (quantiles) on the `density` field.
2. Add the region boundaries and the `no_data` layer in grey: territory without census data must still appear on the map.
3. Make an A4 layout (map, title, legend, scale bar, source) and export `population.png` and `population.pdf`.

??? success "Solution 2.1"
    ```python
    from qgis.PyQt.QtGui import QColor

    layer = QgsVectorLayer(base + '/part_1/municipalities_stats.gpkg', 'Density, people/km²', 'ogr')

    values = sorted(f['density'] for f in layer.getFeatures())
    breaks = [values[0]] + [values[len(values) * i // 5] for i in range(1, 5)] + [values[-1]]
    colors = ['#ffffcc', '#a1dab4', '#41b6c4', '#2c7fb8', '#253494']

    ranges = []
    for low, high, color in zip(breaks[:-1], breaks[1:], colors):
        symbol = QgsFillSymbol.createSimple({'color': color, 'outline_color': '#666666', 'outline_width': '0.1'})
        ranges.append(QgsRendererRange(low, high, symbol, f'{low:.0f} - {high:.0f}'))
    layer.setRenderer(QgsGraduatedSymbolRenderer('density', ranges))
    QgsProject.instance().addMapLayer(layer)
    ```

??? success "Solution 2.2"
    ```python
    no_data = QgsVectorLayer(gpkg + '|layername=no_data', 'No data', 'ogr')
    no_data.renderer().setSymbol(QgsFillSymbol.createSimple({'color': '#cccccc', 'outline_style': 'no'}))

    regions = QgsVectorLayer(gpkg + '|layername=regions', 'Regions', 'ogr')
    regions.renderer().setSymbol(QgsFillSymbol.createSimple(
        {'style': 'no', 'outline_color': '#000000', 'outline_width': '0.5'}))

    QgsProject.instance().addMapLayer(no_data)
    QgsProject.instance().addMapLayer(regions)
    ```

??? success "Solution 2.3"
    ```python
    from qgis.PyQt.QtGui import QFont

    os.makedirs(base + '/part_2', exist_ok=True)
    project = QgsProject.instance()
    project.setCrs(utm)

    layout = QgsPrintLayout(project)
    layout.initializeDefaults()                      # A4, landscape
    layout.setName('population')

    def place(item, x, y, w=None, h=None):
        layout.addLayoutItem(item)
        item.attemptMove(QgsLayoutPoint(x, y, QgsUnitTypes.LayoutMillimeters))
        if w:
            item.attemptResize(QgsLayoutSize(w, h, QgsUnitTypes.LayoutMillimeters))

    map_item = QgsLayoutItemMap(layout)
    place(map_item, 10, 22, 277, 160)
    map_item.setCrs(utm)
    map_item.setLayers([regions, layer, no_data])    # first is drawn on top
    extent = QgsCoordinateTransform(regions.crs(), utm, project).transformBoundingBox(regions.extent())
    extent.scale(1.05)
    map_item.zoomToExtent(extent)

    title = QgsLayoutItemLabel(layout)
    title.setText('Georgia: population density, 2024')
    title.setFont(QFont('Sans', 18))
    place(title, 10, 8, 277, 12)

    legend = QgsLayoutItemLegend(layout)
    legend.setLinkedMap(map_item)
    legend.setLegendFilterByMapEnabled(False)
    legend.setAutoUpdateModel(False)
    root = legend.model().rootGroup()
    root.removeAllChildren()
    for item in (layer, no_data, regions):
        root.addLayer(item)
    place(legend, 220, 24)

    bar = QgsLayoutItemScaleBar(layout)
    bar.setLinkedMap(map_item)
    bar.applyDefaultSize()
    bar.setStyle('Single Box')
    place(bar, 14, 170)

    source = QgsLayoutItemLabel(layout)
    source.setText('Geostat (population, 2024); © OpenStreetMap contributors (ODbL)')
    source.setFont(QFont('Sans', 8))
    place(source, 10, 190, 277, 8)

    exporter = QgsLayoutExporter(layout)
    exporter.exportToImage(base + '/part_2/population.png', QgsLayoutExporter.ImageExportSettings())
    exporter.exportToPdf(base + '/part_2/population.pdf', QgsLayoutExporter.PdfExportSettings())
    ```
