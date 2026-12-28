"""მე-3 თემის სასწავლო GeoPackage-ის აწყობა Geofabrik-ის OSM shapefile-ებიდან.

გაშვება:  python3 scripts/make_topic03_data.py <geofabrik_shp_საქაღალდე>
წყარო:    https://download.geofabrik.de/europe/georgia-latest-free.shp.zip
ახალი ამონაწერით აწყობისას გვერდებზე მითითებული რაოდენობები შეიცვლება.
"""
import os
import sys

from qgis.core import (QgsApplication, QgsCoordinateTransformContext, QgsFeature,
                       QgsFeatureRequest, QgsGeometry, QgsRectangle, QgsVectorFileWriter,
                       QgsVectorLayer)

from georgia_regions import full_regions

src = sys.argv[1]
out = os.path.join(os.path.dirname(__file__), '..', 'docs', 'Programming', 'PyQGIS',
                   'sample_data', 'topic_03', 'topic03_osm.gpkg')

app = QgsApplication([], False)
app.initQgis()


def load(name):
    layer = QgsVectorLayer(os.path.join(src, name + '.shp'), name, 'ogr')
    assert layer.isValid(), name
    return layer


def write(name, layer, features, fields, simplify=0):
    kind = {0: 'Point', 1: 'MultiLineString', 2: 'MultiPolygon'}[int(layer.geometryType())]
    mem = QgsVectorLayer(kind + '?crs=EPSG:4326', name, 'memory')
    mem.dataProvider().addAttributes([layer.fields().field(f) for f in fields])
    mem.updateFields()
    rows = []
    for f in features:
        g = QgsGeometry(f.geometry())
        if simplify:
            g = g.simplify(simplify).makeValid()
        if kind != 'Point':
            g.convertToMultiType()
        row = QgsFeature(mem.fields())
        row.setGeometry(g)
        row.setAttributes([f[x] for x in fields])
        rows.append(row)
    ok, _ = mem.dataProvider().addFeatures(rows)
    assert ok, name
    opts = QgsVectorFileWriter.SaveVectorOptions()
    opts.driverName = 'GPKG'
    opts.layerName = name
    if os.path.exists(out):
        opts.actionOnExistingFile = QgsVectorFileWriter.CreateOrOverwriteLayer
    res = QgsVectorFileWriter.writeAsVectorFormatV3(mem, out, QgsCoordinateTransformContext(), opts)
    assert res[0] == QgsVectorFileWriter.NoError, res
    print(name, len(rows))


if os.path.exists(out):
    os.remove(out)

adm = load('gis_osm_adminareas_a_free_1')
def admin_features():
    """რეგიონები სრული ტერიტორიით + საქართველოს მუნიციპალიტეტები."""
    for name, (osm_id, geom) in full_regions(src).items():
        f = QgsFeature(adm.fields())
        f.setGeometry(geom)
        f['osm_id'], f['fclass'], f['name'] = osm_id, 'admin_level4', name
        yield f
    for f in adm.getFeatures(QgsFeatureRequest().setFilterExpression("\"fclass\" = 'admin_level6'")):
        # საოკუპაციო რეჟიმის „რაიონები“ (არაქართული სახელებით) არ შედის
        if any('ა' <= ch <= 'ჿ' for ch in f['name'] or ''):
            yield f


write('admin', adm, admin_features(), ['osm_id', 'fclass', 'name'], simplify=0.0002)

places = load('gis_osm_places_free_1')
write('places', places, places.getFeatures(), ['osm_id', 'fclass', 'population', 'name'])

batumi = next(adm.getFeatures(QgsFeatureRequest().setFilterExpression(
    "\"name\" = 'ბათუმი' AND \"fclass\" = 'admin_level6'"))).geometry()


def inside(layer, area):
    engine = QgsGeometry.createGeometryEngine(area.constGet())
    engine.prepareGeometry()
    request = QgsFeatureRequest().setFilterRect(area.boundingBox())
    return [f for f in layer.getFeatures(request) if engine.intersects(f.geometry().constGet())]


pois = load('gis_osm_pois_free_1')
write('pois', pois, inside(pois, batumi), ['osm_id', 'fclass', 'name'])

roads = load('gis_osm_roads_free_1')
write('roads', roads, inside(roads, batumi),
      ['osm_id', 'fclass', 'name', 'ref', 'oneway', 'maxspeed', 'bridge', 'tunnel'])

# შენობები მხოლოდ ქალაქის ცენტრიდან, რომ ფაილი მცირე დარჩეს
centre = QgsGeometry.fromRect(QgsRectangle(41.625, 41.640, 41.655, 41.656))
buildings = load('gis_osm_buildings_a_free_1')
write('buildings', buildings, inside(buildings, centre), ['osm_id', 'type', 'name'])
