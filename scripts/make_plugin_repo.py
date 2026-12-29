"""Pack plugins/layer_passport and write the plugins.xml of the custom QGIS repository on the site."""
import configparser
import zipfile
from pathlib import Path
from xml.etree import ElementTree as ET

ROOT = Path(__file__).resolve().parent.parent
SOURCE = ROOT / 'plugins' / 'layer_passport'
TARGET = ROOT / 'docs/Programming/PyQGIS/sample_data/topic_15'
URL = 'https://osdoc.qgis.ge/Programming/PyQGIS/sample_data/topic_15'
FILES = ('__init__.py', 'plugin.py', 'inspector.py', 'metadata.txt', 'icon.svg', 'README.md', 'LICENSE')

TARGET.mkdir(parents=True, exist_ok=True)
with zipfile.ZipFile(TARGET / 'layer_passport.zip', 'w') as archive:
    for name in FILES:    # fixed order, date and mode: the same bytes on every run
        info = zipfile.ZipInfo(f'layer_passport/{name}', (2026, 1, 1, 0, 0, 0))
        info.external_attr = 0o644 << 16
        archive.writestr(info, (SOURCE / name).read_bytes(), zipfile.ZIP_DEFLATED)

parser = configparser.ConfigParser(interpolation=None)
parser.read(SOURCE / 'metadata.txt', encoding='utf-8')
meta = parser['general']

plugins = ET.Element('plugins')
plugin = ET.SubElement(plugins, 'pyqgis_plugin', name=meta['name'], version=meta['version'])
for tag, value in (
        ('description', meta['description']), ('about', meta['about']), ('version', meta['version']),
        ('qgis_minimum_version', meta['qgisMinimumVersion']), ('qgis_maximum_version', '3.99'),
        ('homepage', meta['homepage']), ('file_name', 'layer_passport.zip'),
        ('author_name', meta['author']), ('download_url', f'{URL}/layer_passport.zip'),
        ('experimental', meta['experimental']), ('deprecated', meta['deprecated']),
        ('tracker', meta['tracker']), ('repository', meta['repository']), ('tags', meta['tags'])):
    ET.SubElement(plugin, tag).text = value
ET.indent(plugins)
ET.ElementTree(plugins).write(TARGET / 'plugins.xml', encoding='utf-8', xml_declaration=True)
print(TARGET)
