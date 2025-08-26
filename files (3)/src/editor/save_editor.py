from PyQt5.QtWidgets import QWidget, QVBoxLayout, QLabel, QPushButton, QFileDialog

class SaveEditor(QWidget):
    def __init__(self):
        super().__init__()
        self.layout = QVBoxLayout()
        self.setLayout(self.layout)
        self.label = QLabel("Système de sauvegarde/chargement")
        self.layout.addWidget(self.label)
        self.save_btn = QPushButton("Sauvegarder projet")
        self.save_btn.clicked.connect(self.save_project)
        self.layout.addWidget(self.save_btn)
        self.load_btn = QPushButton("Charger projet")
        self.load_btn.clicked.connect(self.load_project)
        self.layout.addWidget(self.load_btn)

    def save_project(self):
        file_path, _ = QFileDialog.getSaveFileName(self, "Sauvegarder projet", "", "JSON Files (*.json)")
        if file_path[0]:
            with open(file_path[0], "w", encoding="utf-8") as f:
                f.write("{}") # Sauvegarde vide pour exemple
            self.label.setText("Projet sauvegardé !")

    def load_project(self):
        file_path, _ = QFileDialog.getOpenFileName(self, "Charger projet JSON", "", "JSON Files (*.json)")
        if file_path:
            self.label.setText("Projet chargé ! (exemple)")