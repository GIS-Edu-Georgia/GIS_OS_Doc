# 📝 Assignment 8

**Required topics:** [QGIS command and automation](../PyQGIS_topics/PyQGIS_Processing_Automation.md), [Debugging a script](../PyQGIS_topics/PyQGIS_Debugging.md), [Vector geoprocessing](../PyQGIS_topics/PyQGIS_Vector_Processing.md)

**Data:** regions, major roads (motorway, trunk, primary) and rivers (© OpenStreetMap contributors, ODbL).

**Files to download:**

- [`topic06_data.zip`](../sample_data/topic_06/topic06_data.zip){ download }: `topic06.gpkg` and `geostat_population_2024.csv`. Extract into the `data` subfolder of your working folder.

In the solutions `base` is your working folder ([common helper code](index.md#solutions)). The steps depend on each other, so run them in order in the same console.

---

## Part 1 (folder: `part_1`)

1. In a loop, without repeating code by hand: clip the roads and rivers by each region and save them in `part_1/regions` with Latin file names (for example `Kakheti_roads.gpkg`).
2. Create `report.csv`: region, area (km²), road length, river length and road density (km/km²).

??? success "Solution 1.1"
    ```python
    import os

    gpkg = base + '/data/topic06.gpkg'
    utm = QgsCoordinateReferenceSystem('EPSG:32638')
    LATIN = {
        'აფხაზეთის ავტონომიური რესპუბლიკა': 'Abkhazia', 'აჭარის ავტონომიური რესპუბლიკა': 'Adjara',
        'გურია': 'Guria', 'თბილისი': 'Tbilisi', 'იმერეთი': 'Imereti', 'კახეთი': 'Kakheti',
        'მცხეთა-მთიანეთი': 'Mtskheta_Mtianeti', 'რაჭა-ლეჩხუმი და ქვემო სვანეთი': 'Racha',
        'სამეგრელო-ზემო სვანეთი': 'Samegrelo', 'სამცხე-ჯავახეთი': 'Samtskhe_Javakheti',
        'ქვემო ქართლი': 'Kvemo_Kartli', 'შიდა ქართლი': 'Shida_Kartli'}

    regions = QgsVectorLayer(gpkg + '|layername=regions', 'regions', 'ogr')
    os.makedirs(base + '/part_1/regions', exist_ok=True)

    def to_utm(source):
        return processing.run('native:reprojectlayer', {
            'INPUT': source, 'TARGET_CRS': utm, 'OUTPUT': 'memory:'})['OUTPUT']

    lines = {name: to_utm(f'{gpkg}|layername={name}') for name in ('roads', 'rivers')}
    regions_utm = to_utm(regions)

    clipped = {}
    for region in regions_utm.getFeatures():
        latin = LATIN[region['name']]
        regions_utm.selectByIds([region.id()])
        one = processing.run('native:saveselectedfeatures', {
            'INPUT': regions_utm, 'OUTPUT': 'memory:'})['OUTPUT']
        for name, layer in lines.items():
            path = f'{base}/part_1/regions/{latin}_{name}.gpkg'
            processing.run('native:clip', {'INPUT': layer, 'OVERLAY': one, 'OUTPUT': path})
            clipped[latin, name] = path
        print(latin, 'OK')
    regions_utm.removeSelection()
    ```

??? success "Solution 1.2"
    ```python
    import csv

    def total_km(path):
        layer = QgsVectorLayer(path, 'clip', 'ogr')
        return sum(f.geometry().length() for f in layer.getFeatures()) / 1000

    with open(base + '/part_1/report.csv', 'w', newline='', encoding='utf-8-sig') as f:
        writer = csv.writer(f)
        writer.writerow(['region', 'area_km2', 'roads_km', 'rivers_km', 'road_km_per_km2'])
        for region in regions_utm.getFeatures():
            latin = LATIN[region['name']]
            area = region.geometry().area() / 1_000_000
            roads = total_km(clipped[latin, 'roads'])
            rivers = total_km(clipped[latin, 'rivers'])
            writer.writerow([region['name'], round(area, 1), round(roads, 1), round(rivers, 1), round(roads / area, 3)])
    ```

---

## Part 2 (folder: `part_2`)

1. Write a Processing algorithm `line_density`: it takes a polygon and a line layer and adds the fields `length_km`, `lines` and `km_per_km2` to the polygons. Save it as `line_density.py` and add it to the Toolbox (**Add Script to Toolbox…**).
2. Run it from the console with `processing.run` for roads and rivers and print the region with the highest density.
3. Compare the result with `report.csv`. If the numbers differ, find out why.

??? success "Solution 2.1"
    ```python
    from qgis import processing
    from qgis.core import (QgsCoordinateReferenceSystem, QgsProcessing, QgsProcessingAlgorithm,
                           QgsProcessingException, QgsProcessingParameterFeatureSink,
                           QgsProcessingParameterFeatureSource)


    class LineDensity(QgsProcessingAlgorithm):
        def name(self):
            return 'line_density'

        def displayName(self):
            return 'Line density in polygons'

        def createInstance(self):
            return LineDensity()

        def shortHelpString(self):
            return 'Adds length_km, lines (count) and km_per_km2 to every polygon. Measured in UTM 38N.'

        def initAlgorithm(self, config=None):
            self.addParameter(QgsProcessingParameterFeatureSource(
                'POLYGONS', 'Polygons', [QgsProcessing.TypeVectorPolygon]))
            self.addParameter(QgsProcessingParameterFeatureSource(
                'LINES', 'Lines', [QgsProcessing.TypeVectorLine]))
            self.addParameter(QgsProcessingParameterFeatureSink('OUTPUT', 'Density'))

        def processAlgorithm(self, parameters, context, feedback):
            def run(algorithm, **params):
                result = processing.run(algorithm, params, context=context, feedback=feedback,
                                        is_child_algorithm=True)
                if feedback.isCanceled():
                    raise QgsProcessingException('Cancelled')
                return result['OUTPUT']

            utm = QgsCoordinateReferenceSystem('EPSG:32638')
            polygons = run('native:reprojectlayer', INPUT=parameters['POLYGONS'], TARGET_CRS=utm, OUTPUT='memory:')
            lines = run('native:reprojectlayer', INPUT=parameters['LINES'], TARGET_CRS=utm, OUTPUT='memory:')
            summed = run('native:sumlinelengths', POLYGONS=polygons, LINES=lines,
                         LEN_FIELD='length_m', COUNT_FIELD='lines', OUTPUT='memory:')
            with_km = run('native:fieldcalculator', INPUT=summed, FIELD_NAME='length_km', FIELD_TYPE=0,
                          FIELD_LENGTH=12, FIELD_PRECISION=2, FORMULA='"length_m" / 1000', OUTPUT='memory:')
            result = run('native:fieldcalculator', INPUT=with_km, FIELD_NAME='km_per_km2', FIELD_TYPE=0,
                         FIELD_LENGTH=12, FIELD_PRECISION=3,
                         FORMULA='"length_km" / (area($geometry) / 1000000)', OUTPUT=parameters['OUTPUT'])
            return {'OUTPUT': result}
    ```

??? success "Solution 2.2"
    ```python
    import os
    os.makedirs(base + '/part_2', exist_ok=True)
    gpkg = base + '/data/topic06.gpkg'

    for name in ('roads', 'rivers'):
        out = f'{base}/part_2/density_{name}.gpkg'
        processing.run('script:line_density', {
            'POLYGONS': gpkg + '|layername=regions',
            'LINES': f'{gpkg}|layername={name}',
            'OUTPUT': out})
        layer = QgsVectorLayer(out, name, 'ogr')
        top = max(layer.getFeatures(), key=lambda f: f['km_per_km2'])
        print(name, top['name'], top['km_per_km2'])
    ```
    > Both ways measure in UTM 38N, so the numbers should practically agree. A small difference is possible because `native:sumlinelengths` measures on the ellipsoid, while `geometry().length()` measures on the map plane.
