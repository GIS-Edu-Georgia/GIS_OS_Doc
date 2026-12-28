MD = {}
MD[0] = r'''
# PyQGIS online: checking the environment

This notebook checks that PyQGIS (`qgis.core`) works correctly in the Binder environment, with nothing installed.

Run the cells in order (**Shift+Enter**). The first cell initialises QGIS, so it is a little slower than the others.
'''
MD[1] = '## 1. Initialising QGIS'
MD[4] = '## 2. Geometry and a buffer'
MD[6] = '## 3. Coordinate system transformation (WGS 84 → UTM 38N)'
MD[8] = '## 4. A layer in memory'
MD[10] = '## 5. A Processing algorithm'
CODE = {
    3: [('# გრაფიკული ეკრანის გარეშე', '# no graphical display'), ('"QGIS ვერსია:"', '"QGIS version:"')],
    5: [('"ფართობი:"', '"Area:"'), ('"გარსშემოსაზღვრელი მართკუთხედი:"', '"Bounding box:"')],
    9: [('("თბილისი", 44.8, 41.7), ("ბათუმი", 41.6, 41.6), ("ქუთაისი", 42.7, 42.3)', '("Tbilisi", 44.8, 41.7), ("Batumi", 41.6, 41.6), ("Kutaisi", 42.7, 42.3)'),
        ('"ობიექტები:"', '"Features:"'), ('"ფენის ექსტენტი:"', '"Layer extent:"')],
    11: [('# native ალგორითმებს თვითონ რეგისტრირებს', '# registers the native algorithms itself'), ('"ბუფერირებული ობიექტები:"', '"Buffered features:"')],
}
