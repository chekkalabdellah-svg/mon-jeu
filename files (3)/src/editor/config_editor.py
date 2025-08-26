from PyQt5.QtWidgets import QWidget, QVBoxLayout, QLabel, QComboBox, QCheckBox

class ConfigEditor(QWidget):
    def __init__(self):
        super().__init__()
        self.layout = QVBoxLayout(self)
        self.label = QLabel("Options du moteur")
        self.layout.addWidget(self.label)
        self.language_combo = QComboBox()
        self.language_combo.addItems(["Français", "English", "Español"])
        self.layout.addWidget(self.language_combo)
        self.fullscreen_cb = QCheckBox("Mode plein écran")
        self.layout.addWidget(self.fullscreen_cb)