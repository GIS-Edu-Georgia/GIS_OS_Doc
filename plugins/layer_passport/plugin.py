# SPDX-License-Identifier: GPL-2.0-or-later
"""Menu entry and window of Layer Passport."""
from pathlib import Path

from qgis.core import QgsProject, QgsSettings
from qgis.PyQt.QtCore import Qt
from qgis.PyQt.QtGui import QIcon
from qgis.PyQt.QtWidgets import (QAction, QApplication, QDialog, QFileDialog, QHBoxLayout, QLabel, QPushButton,
                                 QTableWidget, QTableWidgetItem, QVBoxLayout)

from .inspector import COLUMNS, HEADERS, inspect_layers, write_csv

TITLE = 'Layer Passport'


class PassportDialog(QDialog):
    def __init__(self, parent=None):
        super().__init__(parent)
        locale = str(QgsSettings().value('locale/userLocale', 'en'))
        self.lang = 'ka' if locale.startswith('ka') else 'en'
        self.rows = []
        self.setWindowTitle(TITLE)
        self.resize(1100, 360)

        self.table = QTableWidget(0, len(COLUMNS))
        self.table.setHorizontalHeaderLabels(HEADERS[self.lang])
        self.table.setEditTriggers(QTableWidget.EditTrigger.NoEditTriggers)
        self.summary = QLabel()

        refresh = QPushButton(self.t('განახლება', 'Refresh'))
        refresh.clicked.connect(self.refresh)
        self.export = QPushButton(self.t('CSV-ად შენახვა…', 'Save as CSV…'))
        self.export.clicked.connect(self.save)

        buttons = QHBoxLayout()
        buttons.addWidget(refresh)
        buttons.addWidget(self.export)
        buttons.addStretch()
        layout = QVBoxLayout(self)
        layout.addWidget(self.table)
        layout.addWidget(self.summary)
        layout.addLayout(buttons)

    def t(self, ka, en):
        return ka if self.lang == 'ka' else en

    def refresh(self):
        QApplication.setOverrideCursor(Qt.CursorShape.WaitCursor)
        try:
            self.rows = inspect_layers(QgsProject.instance().mapLayers().values(), self.lang)
        finally:
            QApplication.restoreOverrideCursor()
        self.table.setRowCount(len(self.rows))
        for number, row in enumerate(self.rows):
            for index, column in enumerate(COLUMNS):
                item = QTableWidgetItem(str(row[column]))
                item.setToolTip(str(row[column]))
                self.table.setItem(number, index, item)
        self.table.resizeColumnsToContents()
        self.export.setEnabled(bool(self.rows))
        noted = sum(bool(row['notes']) for row in self.rows)
        self.summary.setText(
            self.t(f'ვექტორული შრე: {len(self.rows)} · შენიშვნით: {noted}',
                   f'Vector layers: {len(self.rows)} · with notes: {noted}')
            if self.rows else self.t('პროექტში ვექტორული შრე არ არის.', 'The project has no vector layers.'))

    def save(self):
        path, _ = QFileDialog.getSaveFileName(self, TITLE, 'layer_passport.csv', 'CSV (*.csv)')
        if not path:
            return
        try:
            write_csv(self.rows, path, self.lang)
        except OSError as error:
            self.summary.setText(str(error))
            return
        self.summary.setText(self.t(f'შენახულია: {path}', f'Saved: {path}'))


class LayerPassport:
    def __init__(self, iface):
        self.iface = iface
        self.action = None
        self.dialog = None

    def initGui(self):
        icon = QIcon(str(Path(__file__).with_name('icon.svg')))
        self.action = QAction(icon, TITLE, self.iface.mainWindow())
        self.action.triggered.connect(self.show)
        self.iface.addPluginToVectorMenu(TITLE, self.action)
        self.iface.addToolBarIcon(self.action)

    def show(self):
        if self.dialog is None:
            self.dialog = PassportDialog(self.iface.mainWindow())
        self.dialog.refresh()
        self.dialog.show()
        self.dialog.raise_()

    def unload(self):
        self.iface.removePluginVectorMenu(TITLE, self.action)
        self.iface.removeToolBarIcon(self.action)
        if self.dialog is not None:
            self.dialog.close()
            self.dialog.deleteLater()
            self.dialog = None
