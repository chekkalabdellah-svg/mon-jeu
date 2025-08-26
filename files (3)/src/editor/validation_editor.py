from PyQt5.QtWidgets import QWidget, QVBoxLayout, QLabel, QPushButton, QFileDialog
import json

class ValidationEditor(QWidget):
    def __init__(self):
        super().__init__()
        self.layout = QVBoxLayout(self)
        self.label = QLabel("Validation de données JSON")
        self.layout.addWidget(self.label)
        self.check_btn = QPushButton("Vérifier un fichier JSON")
        self.check_btn.clicked.connect(self.check_json)
        self.layout.addWidget(self.check_btn)

    def check_json(self):
        file_path, _ = QFileDialog.getOpenFileName(self, "Vérifier JSON", "", "JSON Files (*.json)")
        if file_path:
            try:
                with open(file_path, encoding="utf-8") as f:
                    json.load(f)
                self.label.setText("Fichier JSON valide !")
            except Exception as e:
                self.label.setText(f"Erreur de validation : {e}")