# 📝 Assignment 5

**Required topics:** [DEM processing](../PyQGIS_topics/PyQGIS_Raster_DEM.md), [Raster statistics](../PyQGIS_topics/PyQGIS_Raster_Statistics.md)

**Data:** SRTM tile `N42E042.hgt` (SRTMGL1, 1 arc-second ≈ 30 m, EPSG:4326).

**Files to download:**

- [`SRTM_N42E042_N42E043.7z`](https://github.com/GIS-Edu-Georgia/GIS_OS_Doc/releases/download/srtm-data-v1/SRTM_N42E042_N42E043.7z): SRTM tiles (18 MB, 52 MB after extraction; requires [7-Zip](https://www.7-zip.org/)). For this assignment you need only `N42E042.hgt`.

---

## Part 1 (folder: `part_1`)

1. From the raster tile `N42E042`, build contour lines with a 100 m interval. Save them as `contours_100.shp`.
2. Build a histogram of the same raster with 15 bins.
3. From the extent (frame) of the same raster, build a polygon layer with geometry. Save it as `N42E042_extent.shp`.

??? success "Solution 1.1"
    ```python
    dem = base + '/Raster/N42E042.hgt'

    processing.run('gdal:contour', {
        'INPUT': dem, 'BAND': 1,
        'INTERVAL': 100,           # contour interval in metres
        'FIELD_NAME': 'ELEV',      # attribute that stores the elevation
        'CREATE_3D': False, 'IGNORE_NODATA': False,
        'NODATA': None, 'OFFSET': 0, 'EXTRA': '',
        'OUTPUT': base + '/shp/contours_100.shp'})
    ```

??? success "Solution 1.2"
    ```python
    import matplotlib.pyplot as plt

    rl = QgsRasterLayer(dem, 'N42E042')
    st = rl.dataProvider().bandStatistics(1, QgsRasterBandStats.All)
    bins = 15
    h = rl.dataProvider().histogram(1, bins, st.minimumValue, st.maximumValue)

    step = (st.maximumValue - st.minimumValue) / bins
    xs = [st.minimumValue + i * step for i in range(bins)]
    plt.bar(xs, h.histogramVector, width=step, align='edge')
    plt.xlabel('Elevation (m)'); plt.ylabel('Pixels')
    plt.savefig(base + '/Raster/histogram_15.png')
    plt.show()
    ```

??? success "Solution 1.3"
    ```python
    processing.run('native:polygonfromlayerextent', {
        'INPUT': dem,
        'ROUND_TO': 0,             # 0: exact extent, no rounding
        'OUTPUT': base + '/shp/N42E042_extent.shp'})
    ```

---

## Part 2 (folder: `part_2`)

1. From the raster tile `N42E042`, build contour lines with a 100 m interval.
2. From the same contour lines, run a TIN interpolation (the raster separately, the vector layer separately).
3. Build a histogram of the same raster with 15 bins.

??? success "Solution 2.1"
    The same code as in Solution 1.1, with the output saved in the `part_2` folder.

??? success "Solution 2.2"
    ```python
    # 1) Simplify the contours. The 100 m contours of the whole tile have
    #    about 1.5 million vertices, which is too much for the TIN algorithm.
    processing.run('native:simplifygeometries', {
        'INPUT': base + '/shp/contours_100.shp',
        'METHOD': 0,               # distance (Douglas-Peucker)
        'TOLERANCE': 0.002,        # degrees, about 200 m
        'OUTPUT': base + '/shp/contours_100_simpl.shp'})

    # 2) TIN interpolation
    lyr = QgsVectorLayer(base + '/shp/contours_100_simpl.shp', 'c', 'ogr')
    idx = lyr.fields().indexOf('ELEV')
    ext = QgsRasterLayer(dem, 'N42E042').extent()

    processing.run('qgis:tininterpolation', {
        # layer :: ~ :: 0 (features) :: ~ :: field index :: ~ :: 1 (value)
        'INTERPOLATION_DATA': f"{lyr.source()}::~::0::~::{idx}::~::1",
        'METHOD': 0,               # 0: linear, 1: Clough-Toucher
        'EXTENT': f"{ext.xMinimum()},{ext.xMaximum()},{ext.yMinimum()},{ext.yMaximum()} [EPSG:4326]",
        'PIXEL_SIZE': 0.003,       # degrees, about 300 m
        'OUTPUT': base + '/Raster/tin_interp.tif',            # raster
        'TRIANGULATION': base + '/shp/tin_triangulation.shp'  # vector (triangle edges)
    })
    ```
    > Do not interpolate the full-resolution contours with a fine pixel size: the process takes very long, the triangulation file grows to hundreds of megabytes and QGIS may crash. Simplifying the lines and using a coarser pixel keeps the run to a few seconds. The `tin_triangulation.shp` output is about 50 MB.

??? success "Solution 2.3"
    The same code as in Solution 1.2, with the output saved in the `part_2` folder.
