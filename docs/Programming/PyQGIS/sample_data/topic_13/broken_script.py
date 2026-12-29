# სავარჯიშო სკრიპტი განზრახ დაშვებული შეცდომებით / practice script with planted mistakes
from qgis.core import QgsProject, QgsVectorLayer, QgsField, QgsCoordinateReferenceSystem
from qgis.PyQt.QtCore import QVariant

path = 'C:\gis\tbilisi\roads.shp'
roads = QgsVectorLayer(path, 'roads', 'ogr')
parks = QgsProject.instence().mapLayersByName('parks')[0]
crs = QgsCoordinateReferenceSystem('EPSG 32638')

roads.startEditing()
roads.addAttribute(QgsField('len_m', QVariant.int))
for feature in roads.getFeatures():
    length = feature.geometry().length()
    feature['len_m'] = lenght
    roads.updateFeature(feature)

buffered = processing.run('native:bufer', {'INPUT': roads, 'DISTANCE': 50, 'OUTPUT': 'memory:'})
clipped = processing.run('native:clip', {'INPUT': roads, 'OVERLY': parks, 'OUTPUT': 'memory:'})
if clipped == None:
    print('empty')
