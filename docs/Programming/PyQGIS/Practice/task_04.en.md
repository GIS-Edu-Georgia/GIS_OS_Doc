# 📝 Assignment 4

**Required topics:** [DEM processing](../PyQGIS_topics/PyQGIS_Raster_DEM.md), [Vector processing](../PyQGIS_topics/PyQGIS_Vector_Processing.md)

**Data:** SRTM tiles `N42E042.hgt`, `N42E043.hgt` (SRTMGL1, 1 arc-second ≈ 30 m, EPSG:4326) and the OpenStreetMap layer `gis_osm_adminareas_a_free_1.shp` (EPSG:4326).

**Files to download:**

- [`SRTM_N42E042_N42E043.7z`](https://github.com/GIS-Edu-Georgia/GIS_OS_Doc/releases/download/srtm-data-v1/SRTM_N42E042_N42E043.7z): SRTM tiles `N42E042.hgt`, `N42E043.hgt` (18 MB, 52 MB after extraction; requires [7-Zip](https://www.7-zip.org/)).
- [`OSM_shp_PyQGIS.zip`](https://github.com/GIS-Edu-Georgia/GIS_OS_Doc/releases/download/osm-data-v1/OSM_shp_PyQGIS.zip): OpenStreetMap layers (8 MB); for this assignment you need `gis_osm_adminareas_a_free_1.shp` from the folder `OSM_shp_light_pyQGIS`.

---

## Part 1 (folder: `part_1`)

1. Merge the raster tiles `N42E042` and `N42E043`. Save the result as `dem_merged.tif`.
2. Merge all features of the layer `gis_osm_adminareas_a_free_1` into a single feature to obtain one common boundary. Save it as `adminareas_dissolved`.
3. Clip the merged raster (`dem_merged`) with the merged boundary (`adminareas_dissolved`). Save the result as `dem_clip.tif`.

??? success "Solution 1.1"
    ```python
    tile1 = base + '/Raster/N42E042.hgt'
    tile2 = base + '/Raster/N42E043.hgt'

    processing.run('gdal:merge', {
        'INPUT': [tile1, tile2],
        'PCT': False, 'SEPARATE': False,
        'NODATA_INPUT': None, 'NODATA_OUTPUT': None,
        'OPTIONS': '', 'EXTRA': '',
        'DATA_TYPE': 1,            # Int16 (the SRTM data type)
        'OUTPUT': base + '/Raster/dem_merged.tif'})
    ```

??? success "Solution 1.2"
    ```python
    processing.run('native:dissolve', {
        'INPUT': base + '/shp/gis_osm_adminareas_a_free_1.shp',
        'FIELD': [],               # empty list: all features together
        'OUTPUT': base + '/shp/adminareas_dissolved.shp'})
    ```

??? success "Solution 1.3"
    ```python
    processing.run('gdal:cliprasterbymasklayer', {
        'INPUT': base + '/Raster/dem_merged.tif',
        'MASK': base + '/shp/adminareas_dissolved.shp',
        'SOURCE_CRS': None, 'TARGET_CRS': None, 'TARGET_EXTENT': None,
        'NODATA': -32768,
        'ALPHA_BAND': False,
        'CROP_TO_CUTLINE': False,  # see the note
        'KEEP_RESOLUTION': True, 'SET_RESOLUTION': False,
        'MULTITHREADING': False,
        'OPTIONS': 'COMPRESS=DEFLATE', 'DATA_TYPE': 0, 'EXTRA': '',
        'OUTPUT': base + '/Raster/dem_clip.tif'})
    ```
    > The boundary covers the whole of Georgia and extends far beyond the two tiles. With `CROP_TO_CUTLINE` switched on, the result is stretched to the full extent of the boundary and becomes very large. With it switched off the raster keeps its own extent and the cells outside the boundary become `NODATA`. Both layers are in EPSG:4326, so no reprojection is needed.

---

## Part 2 (folder: `part_2`)

On the raster **`N42E042`** (a single tile, not the merged one):

1. Reproject the raster to EPSG:32638 (UTM 38N), cell size 30 m, *bilinear* resampling. Save it as `N42E042_utm.tif`. (Reason: the raster is in degrees but the heights are in metres, so slope is computed wrongly in a geographic CRS.)
2. On the reprojected raster (`N42E042_utm`) create the slope. Save it as `N42E042_slope.tif`.
3. Create the aspect. Save it as `N42E042_aspect.tif`.
4. Create the hillshade. Save it as `N42E042_hillshade.tif`.

??? success "Solution 2.1 – 2.4"
    ```python
    # 1. Reproject to UTM: the raster is in degrees (EPSG:4326) and the heights in metres,
    # so without UTM the slope would be almost 90° everywhere.
    processing.run('gdal:warpreproject', {
        'INPUT': base + '/Raster/N42E042.hgt',
        'SOURCE_CRS': QgsCoordinateReferenceSystem('EPSG:4326'),
        'TARGET_CRS': QgsCoordinateReferenceSystem('EPSG:32638'),
        'RESAMPLING': 1,           # bilinear
        'NODATA': None, 'TARGET_RESOLUTION': 30,
        'OPTIONS': 'COMPRESS=DEFLATE', 'DATA_TYPE': 0,
        'TARGET_EXTENT': None, 'TARGET_EXTENT_CRS': None,
        'MULTITHREADING': False, 'EXTRA': '',
        'OUTPUT': base + '/Raster/N42E042_utm.tif'})
    dem = base + '/Raster/N42E042_utm.tif'

    # 2. Slope
    processing.run('native:slope', {
        'INPUT': dem, 'Z_FACTOR': 1,
        'OUTPUT': base + '/Raster/N42E042_slope.tif'})

    # 3. Aspect
    processing.run('native:aspect', {
        'INPUT': dem, 'Z_FACTOR': 1,
        'OUTPUT': base + '/Raster/N42E042_aspect.tif'})

    # 4. Hillshade
    processing.run('native:hillshade', {
        'INPUT': dem, 'Z_FACTOR': 1, 'AZIMUTH': 300, 'V_ANGLE': 40,
        'OUTPUT': base + '/Raster/N42E042_hillshade.tif'})
    ```
    > On a DEM in a geographic CRS (degrees) these algorithms take the cell size in degrees but the heights in metres, so the slope is almost 90° everywhere (in a test: mean ≈ 89°, against ≈ 17° after reprojecting to UTM). `Z_FACTOR = 1` is correct only in a metric CRS.
