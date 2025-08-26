from PyQt5.QtWidgets import QWidget, QVBoxLayout, QLabel, QPushButton, QFileDialog

class PluginEditor(QWidget):
    def __init__(self):
        super().__init__()
        self.layout = QVBoxLayout(self)
        self.label = QLabel("Plugins/Extensions")
        self.layout.addWidget(self.label)
        self.load_plugin_btn = QPushButton("Charger un plugin (Python)")
        self.load_plugin_btn.clicked.connect(self.load_plugin)
        self.layout.addWidget(self.load_plugin_btn)

    def load_plugin(self):
        file_path, _ = QFileDialog.getOpenFileName(self, "Charger plugin Python", "", "Python Files (*.py)")
        if file_path:
            self.label.setText(f"Plugin chargé : {file_path}")