# SPDX-License-Identifier: GPL-2.0-or-later
"""Read-only checks of a vector layer. No GUI code here, so it can be tested on its own."""
import csv

from qgis.core import NULL, QgsVectorLayer, QgsWkbTypes

COLUMNS = ('name', 'geometry', 'features', 'fields', 'crs', 'empty', 'invalid', 'nulls', 'notes')
HEADERS = {
    'ka': ('შრე', 'გეომეტრია', 'ობიექტი', 'ველი', 'CRS', 'ცარიელი', 'არასწორი', 'NULL', 'შენიშვნა'),
    'en': ('Layer', 'Geometry', 'Features', 'Fields', 'CRS', 'Empty', 'Invalid', 'NULL', 'Notes'),
}
NOTES = {
    'no_features': ('შრე ცარიელია', 'the layer has no features'),
    'no_crs': ('CRS არ არის მითითებული', 'no CRS is set'),
    'degrees': ('CRS გრადუსებშია: ფართობისა და სიგრძისთვის გადააპროექტე',
                'CRS is in degrees: reproject before measuring area or length'),
    'empty': ('აქვს გეომეტრიის გარეშე ობიექტები', 'some features have no geometry'),
    'invalid': ('გაასწორე: Fix geometries', 'repair with Fix geometries'),
}


def inspect_layer(layer, lang='en'):
    """One row of the report for a vector layer."""
    spatial = layer.isSpatial()
    features = empty = invalid = nulls = 0
    for feature in layer.getFeatures():
        features += 1
        nulls += sum(value is None or value == NULL for value in feature.attributes())
        if not spatial:
            continue
        geometry = feature.geometry()
        if geometry.isNull() or geometry.isEmpty():
            empty += 1
        elif not geometry.isGeosValid():
            invalid += 1

    crs = layer.crs()
    notes = []
    if not features:
        notes.append('no_features')
    if spatial and not crs.isValid():
        notes.append('no_crs')
    elif spatial and crs.isGeographic():
        notes.append('degrees')
    if empty:
        notes.append('empty')
    if invalid:
        notes.append('invalid')

    column = 0 if lang == 'ka' else 1
    return {
        'name': layer.name(),
        'geometry': QgsWkbTypes.displayString(layer.wkbType()) if spatial else '—',
        'features': features,
        'fields': len(layer.fields()),
        'crs': crs.authid() if spatial else '—',
        'empty': empty,
        'invalid': invalid,
        'nulls': nulls,
        'notes': '; '.join(NOTES[key][column] for key in notes),
    }


def inspect_layers(layers, lang='en'):
    """Rows for every usable vector layer, sorted by name; other layer types are skipped."""
    vectors = [layer for layer in layers if isinstance(layer, QgsVectorLayer) and layer.isValid()]
    return [inspect_layer(layer, lang) for layer in sorted(vectors, key=lambda layer: layer.name().lower())]


def write_csv(rows, path, lang='en'):
    with open(path, 'w', newline='', encoding='utf-8-sig') as handle:
        writer = csv.writer(handle)
        writer.writerow(HEADERS[lang])
        writer.writerows([row[column] for column in COLUMNS] for row in rows)
