"""საქართველოს რეგიონები სრული ტერიტორიით (Geofabrik-ის OSM shapefile-ებიდან).

OSM-ის admin_level4 პოლიგონები ოკუპირებული ტერიტორიის ნაწილს (ყოფილი სამხრეთ ოსეთის
ავტონომიური ოლქი) არც ერთ რეგიონს არ აკუთვნებს. აქ ის საქართველოს ადმინისტრაციულ
დაყოფას უბრუნდება: ახალგორის ნაწილი მცხეთა-მთიანეთს, დანარჩენი შიდა ქართლს.
(ჯავის ტერიტორიის მცირე ნაწილი ფორმალურად იმერეთსა და რაჭას ეკუთვნის; ზუსტი საზღვარი
OSM-ში არ არის, ამიტომ ის შიდა ქართლშია.)
"""
import os

from qgis.core import QgsGeometry, QgsVectorLayer

ABKHAZIA = 'აფხაზეთის ავტონომიური რესპუბლიკა'
ADJARA = 'აჭარის ავტონომიური რესპუბლიკა'


def full_regions(shp_dir):
    """{რეგიონის სახელი: (osm_id, გეომეტრია)} — 12 ერთეული, აფხაზეთის ჩათვლით."""
    layer = QgsVectorLayer(os.path.join(shp_dir, 'gis_osm_adminareas_a_free_1.shp'), 'adm', 'ogr')
    assert layer.isValid()
    regions, south, akhalgori = {}, None, None
    for f in layer.getFeatures():
        level, name, geom = f['fclass'], f['name'] or '', QgsGeometry(f.geometry())
        if level == 'admin_level4':
            name = ABKHAZIA if name.startswith(ABKHAZIA) else name
            regions[name] = (f['osm_id'], geom)
        elif level == 'admin_level3' and 'Осетия' in name:
            south = geom
        elif level == 'admin_level6' and name == 'Ленингоры район':
            akhalgori = geom
    assert len(regions) == 12 and south and akhalgori, sorted(regions)
    covered = QgsGeometry.unaryUnion([g for _, g in regions.values()])
    missing = south.difference(covered)
    for name, part in (('მცხეთა-მთიანეთი', missing.intersection(akhalgori)),
                       ('შიდა ქართლი', missing.difference(akhalgori))):
        osm_id, geom = regions[name]
        # მცირე ბუფერი ორი წყაროს საზღვრებს შორის დარჩენილ ნაკერს ხურავს
        merged = geom.combine(part).buffer(0.0005, 2).buffer(-0.0005, 2)
        regions[name] = (osm_id, merged)
    return regions
