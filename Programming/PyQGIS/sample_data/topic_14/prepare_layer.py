"""QGIS Processing command: fix geometries, reproject, add a measurement field.

GUI:  Processing Toolbox -> Scripts -> Add Script to Toolbox
CLI:  qgis_process run prepare_layer.py -- INPUT=roads.shp OUTPUT=roads_utm.gpkg
"""
from qgis.core import (QgsProcessing, QgsProcessingAlgorithm, QgsProcessingException,
                       QgsProcessingParameterCrs, QgsProcessingParameterFeatureSink,
                       QgsProcessingParameterFeatureSource,
                       QgsWkbTypes)
import processing


class PrepareLayer(QgsProcessingAlgorithm):
    INPUT = 'INPUT'
    TARGET_CRS = 'TARGET_CRS'
    OUTPUT = 'OUTPUT'

    def name(self):
        return 'prepare_layer'

    def displayName(self):
        return 'Prepare layer (fix, reproject, measure)'

    def group(self):
        return 'GIS OS Docs'

    def groupId(self):
        return 'gisosdocs'

    def createInstance(self):
        return PrepareLayer()

    def shortHelpString(self):
        return ('Fixes invalid geometries, reprojects the layer to a projected CRS and adds '
                'area_km2 (polygons) or length_km (lines). Points are only reprojected.\n\n'
                'INPUT: a vector layer.\n'
                'TARGET_CRS: a projected CRS in metres (default EPSG:32638, UTM 38N).\n'
                'OUTPUT: the prepared layer.')

    def initAlgorithm(self, config=None):
        self.addParameter(QgsProcessingParameterFeatureSource(
            self.INPUT, 'Input layer', [QgsProcessing.SourceType.TypeVectorAnyGeometry]))
        self.addParameter(QgsProcessingParameterCrs(self.TARGET_CRS, 'Target CRS', defaultValue='EPSG:32638'))
        self.addParameter(QgsProcessingParameterFeatureSink(self.OUTPUT, 'Prepared layer'))

    def processAlgorithm(self, parameters, context, feedback):
        source = self.parameterAsSource(parameters, self.INPUT, context)
        if source is None:
            raise QgsProcessingException(self.invalidSourceError(parameters, self.INPUT))
        crs = self.parameterAsCrs(parameters, self.TARGET_CRS, context)
        if crs.isGeographic():
            raise QgsProcessingException(f'{crs.authid()} is in degrees. Choose a CRS in metres.')

        def run(algorithm, params):
            if feedback.isCanceled():
                raise QgsProcessingException('Canceled')
            return processing.run(algorithm, {**params, 'OUTPUT': 'TEMPORARY_OUTPUT'}, context=context,
                                  feedback=feedback, is_child_algorithm=True)['OUTPUT']

        layer = run('native:fixgeometries', {'INPUT': parameters[self.INPUT]})
        layer = run('native:reprojectlayer', {'INPUT': layer, 'TARGET_CRS': crs})

        measure = {QgsWkbTypes.GeometryType.PolygonGeometry: ('area_km2', 'area($geometry) / 1000000'),
                   QgsWkbTypes.GeometryType.LineGeometry: ('length_km', 'length($geometry) / 1000')}
        kind = QgsWkbTypes.geometryType(source.wkbType())
        if kind in measure:
            field, formula = measure[kind]
            layer = run('native:fieldcalculator', {'INPUT': layer, 'FIELD_NAME': field, 'FIELD_TYPE': 0,
                                                   'FIELD_PRECISION': 3, 'FORMULA': formula})

        result = processing.run('native:savefeatures', {'INPUT': layer, 'OUTPUT': parameters[self.OUTPUT]},
                                context=context, feedback=feedback, is_child_algorithm=True)
        return {self.OUTPUT: result['OUTPUT']}
