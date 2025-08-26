from PyQt5.QtWidgets import QWidget, QVBoxLayout, QLabel, QPushButton, QFileDialog

class ExportEditor(QWidget):
    def __init__(self):
        super().__init__()
        self.layout = QVBoxLayout()
        self.setLayout(self.layout)
        self.label = QLabel("Exportation du jeu")
        self.layout.addWidget(self.label)
        self.export_btn = QPushButton("Exporter le jeu")
        self.export_btn.clicked.connect(self.export_game)
        self.layout.addWidget(self.export_btn)

    def export_game(self):
        file_path, _ = QFileDialog.getSaveFileName(self, "Exporter le jeu", "", "ZIP Files (*.zip)")
        if file_path[0]:
            self.label.setText("Exportation terminée ! (exemple)")