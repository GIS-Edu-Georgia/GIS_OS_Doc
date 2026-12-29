# შესწორებული ვერსია / corrected version of broken_script.py
from qgis.core import (QgsProject, QgsVectorLayer, QgsField, QgsCoordinateReferenceSystem, edit)
from qgis.PyQt.QtCore import QVariant
import processing

path = r'C:\gis\tbilisi\roads.shp'
roads = QgsVectorLayer(path, 'roads', 'ogr')
if not roads.isValid():
    raise RuntimeError(f'cannot open {path}')

found = QgsProject.instance().mapLayersByName('parks')
if not found:
    raise RuntimeError('add the "parks" layer to the project first')
parks = found[0]
crs = QgsCoordinateReferenceSystem('EPSG:32638')

with edit(roads):
    roads.addAttribute(QgsField('len_m', QVariant.Int))
    roads.updateFields()
    for feature in roads.getFeatures():
        length = feature.geometry().length()
        feature['len_m'] = int(length)
        roads.updateFeature(feature)

buffered = processing.run('native:buffer', {'INPUT': roads, 'DISTANCE': 50, 'OUTPUT': 'memory:'})
clipped = processing.run('native:clip', {'INPUT': roads, 'OVERLAY': parks, 'OUTPUT': 'memory:'})
if clipped is None:
    print('empty')
