"""მე-9 თემის სასწავლო მონაცემების აწყობა (DEM, დახრილობა, ექსპოზიცია).

გაშვება:  python3 scripts/make_topic09_data.py <SRTM_hgt_საქაღალდე>

წყარო: NASA SRTM 1 arc-second (SRTMGL1), საჯარო საკუთრება (public domain).
ვექტორული შრეები და მოსახლეობა აღებულია მე-6 თემის ფაილიდან.
"""
import glob
import os
import sys
import tempfile
import zipfile

from osgeo import gdal

gdal.UseExceptions()
src = sys.argv[1]
data = os.path.join(os.path.dirname(os.path.abspath(__file__)), '..', 'docs', 'Programming',
                    'PyQGIS', 'sample_data')
tmp = tempfile.mkdtemp()
with zipfile.ZipFile(os.path.join(data, 'topic_06', 'topic06_data.zip')) as z:
    z.extractall(tmp)

tiles = sorted(glob.glob(os.path.join(src, '*.hgt')))
assert tiles
vrt = os.path.join(tmp, 'srtm.vrt')
gdal.BuildVRT(vrt, tiles)

OPTIONS = ['COMPRESS=DEFLATE', 'PREDICTOR=2', 'ZLEVEL=9', 'TILED=YES']

# ყაზბეგი (სტეფანწმინდა – მყინვარწვერი), 30 მ
kazbegi = os.path.join(tmp, 'dem_kazbegi_30m.tif')
gdal.Warp(kazbegi, vrt, dstSRS='EPSG:32638', xRes=30, yRes=30, resampleAlg='bilinear',
          outputBounds=(459000, 4713000, 477000, 4731000), dstNodata=-32768,
          creationOptions=OPTIONS)

# მთელი საქართველო, 250 მ, რეგიონების კონტურით ამოჭრილი
georgia = os.path.join(tmp, 'dem_georgia_250m.tif')
# ამოსაჭრელი კონტური: ჯერ გეომეტრიებს ვასწორებთ, თორემ GEOS შეცდომას აბრუნებს
cutline = os.path.join(tmp, 'cutline.gpkg')
gdal.VectorTranslate(cutline, os.path.join(tmp, 'topic06.gpkg'), SQLDialect='sqlite',
                     SQLStatement='SELECT ST_Buffer(ST_Union(ST_MakeValid(geom)), 0.001) AS geom FROM regions',
                     layerName='country')
gdal.Warp(georgia, vrt, dstSRS='EPSG:32638', xRes=250, yRes=250, resampleAlg='average',
          cutlineDSName=cutline, cutlineLayer='country',
          cropToCutline=True, dstNodata=-32768, targetAlignedPixels=True,
          creationOptions=OPTIONS)

out_dir = os.path.join(data, 'topic_09')
os.makedirs(out_dir, exist_ok=True)
with zipfile.ZipFile(os.path.join(out_dir, 'topic09_data.zip'), 'w', zipfile.ZIP_DEFLATED) as z:
    for path in (kazbegi, georgia, os.path.join(tmp, 'topic06.gpkg'),
                 os.path.join(tmp, 'geostat_population_2024.csv')):
        z.write(path, os.path.basename(path))
for path in (kazbegi, georgia):
    d = gdal.Open(path)
    band = d.GetRasterBand(1)
    lo, hi, mean, _ = band.ComputeStatistics(False)
    print(os.path.basename(path), d.RasterXSize, d.RasterYSize, 'min', lo, 'max', hi,
          'mean', round(mean), os.path.getsize(path) // 1024, 'KB')
