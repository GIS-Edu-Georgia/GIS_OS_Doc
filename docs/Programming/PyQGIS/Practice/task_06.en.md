# 📝 Assignment 6

**Required topics:** [DEM processing](../PyQGIS_topics/PyQGIS_Raster_DEM.md), [Raster statistics](../PyQGIS_topics/PyQGIS_Raster_Statistics.md)

**Data:** SRTM tile `N42E042.hgt` (SRTMGL1, 1 arc-second ≈ 30 m, EPSG:4326).

**Files to download:**

- [`SRTM_N42E042_N42E043.7z`](https://github.com/GIS-Edu-Georgia/GIS_OS_Doc/releases/download/srtm-data-v1/SRTM_N42E042_N42E043.7z): SRTM tiles (18 MB, 52 MB after extraction; requires [7-Zip](https://www.7-zip.org/)). For this assignment you need only `N42E042.hgt`.

**Point used in the assignment** (EPSG:32638, WGS 84 / UTM zone 38N): `X = 333174.31`, `Y = 4667368.31`.

---

## Part 1 (folder: `part_1`)

1. From the raster tile `N42E042`, get the minimum and maximum values and save them in a neatly formatted `txt` file (`stats.txt`).
2. Change the coordinate system of the raster to the corresponding UTM zone (EPSG:32638, 30 m cells, bilinear resampling). Save it as `N42E042_utm.tif`.
3. Read the pixel value at the point `X = 333174.31`, `Y = 4667368.31` and print it in the console.

> The point is given in UTM, so the pixel value is read from the reprojected raster. The original raster is in degrees, and the same point would have to be transformed first.

??? success "Solution 1.1"
    ```python
    dem = base + '/Raster/N42E042.hgt'
    rl = QgsRasterLayer(dem, 'N42E042')

    stats = rl.dataProvider().bandStatistics(1, QgsRasterBandStats.All)
    print(f"Min: {stats.minimumValue}, Max: {stats.maximumValue}")   # properties, no ()

    with open(base + '/part_1/stats.txt', 'w', encoding='utf-8') as f:
        f.write('Layer:   N42E042\n')
        f.write(f'Minimum: {stats.minimumValue}\n')
        f.write(f'Maximum: {stats.maximumValue}\n')
    ```

??? success "Solution 1.2"
    ```python
    utm = base + '/Raster/N42E042_utm.tif'

    processing.run('gdal:warpreproject', {
        'INPUT': rl,
        'SOURCE_CRS': None,
        'TARGET_CRS': QgsCoordinateReferenceSystem('EPSG:32638'),
        'RESAMPLING': 1,           # bilinear
        'NODATA': None, 'TARGET_RESOLUTION': 30,
        'OPTIONS': 'COMPRESS=DEFLATE', 'DATA_TYPE': 0,
        'TARGET_EXTENT': None, 'TARGET_EXTENT_CRS': None,
        'MULTITHREADING': False, 'EXTRA': '',
        'OUTPUT': utm})
    ```

??? success "Solution 1.3"
    ```python
    layer = QgsRasterLayer(utm, 'N42E042_utm')
    point = QgsPointXY(333174.31, 4667368.31)      # note the comma

    value, ok = layer.dataProvider().sample(point, 1)
    print('Pixel value:', value, '| inside the raster:', ok)
    ```

---

## Part 2 (folder: `part_2`)

1. Calculate the volume of the tile `N42E042` (`native:rastersurfacevolume`).
2. Clip the tile by an extent (`gdal:cliprasterbyextent`).
3. Clip a square around the point `X = 333174.31`, `Y = 4667368.31`: 30 m in each of the four directions from the point (a 60 × 60 m square).
4. Apply a colour palette to the relief.

> Work with the UTM raster `N42E042_utm.tif`: the volume is calculated in cubic metres only in a metric coordinate system.

??? success "Solution 2.1"
    ```python
    layer = QgsRasterLayer(utm, 'N42E042_utm')

    res = processing.run('native:rastersurfacevolume', {
        'INPUT': layer, 'BAND': 1,
        'LEVEL': 0,                # base level, see the note
        'METHOD': 0,               # 0: only the part above the level
        'OUTPUT_HTML_FILE': base + '/part_2/volume.html',
        'OUTPUT_TABLE': base + '/part_2/volume.csv'})
    print('Volume (m³):', res['VOLUME'])
    print('Area (m²):', res['AREA'], '| pixels:', res['PIXEL_COUNT'])
    ```
    > **Base level (`LEVEL`).** The volume is the sum of (cell height − `LEVEL`) × cell area.
    >
    > - `LEVEL = 0`: the volume above the zero of the height system (above sea level). Use it when the question is "how much matter is above sea level" or when you compare areas.
    > - `LEVEL =` the minimum of the tile (`stats.minimumValue`): the volume of the landform above its own lowest point. Use it when you study the shape itself.
    >
    > The two results differ by (minimum × area). Decide which one answers your question and state it in the report.
    >
    > **Height system.** SRTM heights refer to the EGM96 geoid. Georgia officially uses the *Baltic 1977* height system (`EPSG:5705`). No accurate transformation between the two is applied here, so `LEVEL = 0` is the zero of SRTM, not exactly the zero of Baltic 1977. Do not confuse `EPSG:5705` (height system) with `EPSG:5105`, which is a horizontal Norwegian projection.

??? success "Solution 2.2"
    ```python
    e = layer.extent()
    w, h = e.width(), e.height()
    # the central third of the tile
    ext = f"{e.xMinimum() + w/3},{e.xMaximum() - w/3},{e.yMinimum() + h/3},{e.yMaximum() - h/3} [EPSG:32638]"

    processing.run('gdal:cliprasterbyextent', {
        'INPUT': layer, 'PROJWIN': ext,
        'OVERCRS': False, 'NODATA': None,
        'OPTIONS': 'COMPRESS=DEFLATE', 'DATA_TYPE': 0, 'EXTRA': '',
        'OUTPUT': base + '/part_2/dem_extent_clip.tif'})
    ```

??? success "Solution 2.3"
    ```python
    p = QgsPointXY(333174.31, 4667368.31)
    d = 30                                          # metres in each direction
    ext = f"{p.x() - d},{p.x() + d},{p.y() - d},{p.y() + d} [EPSG:32638]"

    processing.run('gdal:cliprasterbyextent', {
        'INPUT': layer, 'PROJWIN': ext,
        'OVERCRS': False, 'NODATA': None,
        'OPTIONS': '', 'DATA_TYPE': 0, 'EXTRA': '',
        'OUTPUT': base + '/part_2/dem_square.tif'})
    ```
    > With 30 m cells the result is 2 × 2 pixels. GDAL aligns the cut to the cell grid.

??? success "Solution 2.4"
    ```python
    from qgis.PyQt.QtGui import QColor

    shader = QgsRasterShader()
    ramp = QgsColorRampShader()
    ramp.setColorRampType(QgsColorRampShader.Interpolated)
    ramp.setColorRampItemList([
        QgsColorRampShader.ColorRampItem(0,    QColor(0, 0, 255),     'Low'),
        QgsColorRampShader.ColorRampItem(1000, QColor(255, 255, 0),   'Mid'),
        QgsColorRampShader.ColorRampItem(2000, QColor(255, 0, 0),     'High'),
        QgsColorRampShader.ColorRampItem(4000, QColor(255, 255, 255), 'Peak')])
    shader.setRasterShaderFunction(ramp)

    layer.setRenderer(QgsSingleBandPseudoColorRenderer(layer.dataProvider(), 1, shader))
    layer.triggerRepaint()
    ```
    > The maximum of the tile is 3992 m, so the palette is extended to 4000 m. Without the last colour, everything above 2000 m would be painted in one colour.
