"""Dock panel of PyQGIS Script Doctor."""
from inspect import ismodule
from pathlib import Path

from qgis import core
from qgis.core import QgsApplication, QgsSettings
from qgis.PyQt.QtCore import Qt
from qgis.PyQt.QtGui import QColor, QFont, QTextCursor
from qgis.PyQt.QtWidgets import (QAction, QDockWidget, QFileDialog, QHBoxLayout, QLabel, QPlainTextEdit,
                                 QPushButton, QSplitter, QTreeWidget, QTreeWidgetItem, QVBoxLayout, QWidget)

from .checker import check

COLORS = {'error': '#c62828', 'warning': '#b26a00', 'info': '#1565c0'}


def qgis_classes():
    from qgis import gui
    from qgis.PyQt import QtCore
    found = {}
    for module in (core, gui):    # everything `from ... import *` would give, e.g. `edit`
        found.update({n: v for n, v in vars(module).items() if not n.startswith('_') and not ismodule(v)})
    found['QVariant'] = QtCore.QVariant
    return found


def qgis_algorithms():
    return {a.id(): {p.name() for p in a.parameterDefinitions()}
            for a in QgsApplication.processingRegistry().algorithms()}


class Panel(QWidget):
    def __init__(self, parent=None):
        super().__init__(parent)
        locale = str(QgsSettings().value('locale/userLocale', 'en'))
        self.lang = 'ka' if locale.startswith('ka') else 'en'
        t = self.t

        self.editor = QPlainTextEdit()
        font = QFont('monospace')
        font.setStyleHint(QFont.StyleHint.Monospace)
        self.editor.setFont(font)
        self.editor.setLineWrapMode(QPlainTextEdit.LineWrapMode.NoWrap)
        self.editor.setPlaceholderText(t('ჩასვი PyQGIS სკრიპტი ან გახსენი ფაილი…', 'Paste a PyQGIS script or open a file…'))

        self.results = QTreeWidget()
        self.results.setColumnCount(2)
        self.results.setHeaderLabels([t('სტრიქონი', 'Line'), t('რა ვიპოვეთ და რას გირჩევთ', 'Finding and recommendation')])
        self.results.setWordWrap(True)
        self.results.itemActivated.connect(self.go_to)
        self.results.itemClicked.connect(self.go_to)

        self.summary = QLabel()
        open_button = QPushButton(t('ფაილის გახსნა…', 'Open file…'))
        open_button.clicked.connect(self.open_file)
        check_button = QPushButton(t('შემოწმება', 'Check'))
        check_button.clicked.connect(self.run_check)

        buttons = QHBoxLayout()
        buttons.addWidget(open_button)
        buttons.addWidget(check_button)
        buttons.addStretch()
        splitter = QSplitter(Qt.Orientation.Vertical)
        splitter.addWidget(self.editor)
        splitter.addWidget(self.results)
        layout = QVBoxLayout(self)
        layout.addLayout(buttons)
        layout.addWidget(splitter)
        layout.addWidget(self.summary)

    def t(self, ka, en):
        return ka if self.lang == 'ka' else en

    def open_file(self):
        path, _ = QFileDialog.getOpenFileName(self, self.t('სკრიპტი', 'Script'), '', 'Python (*.py)')
        if path:
            self.load(path)

    def load(self, path):
        try:
            self.editor.setPlainText(Path(path).read_text(encoding='utf-8-sig'))
        except (OSError, UnicodeDecodeError) as error:
            self.summary.setText(str(error))
            return
        self.run_check()

    def run_check(self):
        findings = check(self.editor.toPlainText(), self.lang, qgis_classes(), qgis_algorithms())
        self.results.clear()
        for finding in findings:
            item = QTreeWidgetItem([str(finding.line), finding.message])
            item.setForeground(1, QColor(COLORS[finding.level]))
            advice = QTreeWidgetItem(item, ['', finding.advice.replace('`', '')])
            advice.setToolTip(1, finding.advice.replace('`', ''))
            item.setText(1, finding.message.replace('`', ''))
            self.results.addTopLevelItem(item)
            item.setExpanded(True)
        self.results.resizeColumnToContents(0)
        counts = {level: sum(f.level == level for f in findings) for level in COLORS}
        self.summary.setText(
            self.t(f"შეცდომა: {counts['error']} · გაფრთხილება: {counts['warning']} · რჩევა: {counts['info']}",
                   f"Errors: {counts['error']} · warnings: {counts['warning']} · tips: {counts['info']}")
            if findings else self.t('პრობლემა ვერ ვიპოვეთ. ეს არ ნიშნავს, რომ სკრიპტი აუცილებლად სწორია.',
                                    'No problems found. That does not prove the script is correct.'))

    def go_to(self, item, _column=0):
        item = item.parent() or item
        block = self.editor.document().findBlockByNumber(int(item.text(0)) - 1)
        cursor = QTextCursor(block)
        cursor.select(QTextCursor.SelectionType.LineUnderCursor)
        self.editor.setTextCursor(cursor)
        self.editor.setFocus()


class ScriptDoctor:
    def __init__(self, iface):
        self.iface = iface
        self.dock = None
        self.action = None

    def initGui(self):
        self.action = QAction(QgsApplication.getThemeIcon('/mIconPythonFile.svg'), 'PyQGIS Script Doctor',
                              self.iface.mainWindow())
        self.action.triggered.connect(self.show)
        self.iface.addPluginToMenu('PyQGIS Script Doctor', self.action)
        self.iface.addToolBarIcon(self.action)

    def show(self):
        if self.dock is None:
            self.dock = QDockWidget('PyQGIS Script Doctor', self.iface.mainWindow())
            self.dock.setObjectName('ScriptDoctorDock')
            self.dock.setWidget(Panel(self.dock))
            self.iface.addDockWidget(Qt.DockWidgetArea.RightDockWidgetArea, self.dock)
        self.dock.show()

    def unload(self):
        self.iface.removePluginMenu('PyQGIS Script Doctor', self.action)
        self.iface.removeToolBarIcon(self.action)
        if self.dock is not None:
            self.iface.removeDockWidget(self.dock)
            self.dock.deleteLater()
            self.dock = None
