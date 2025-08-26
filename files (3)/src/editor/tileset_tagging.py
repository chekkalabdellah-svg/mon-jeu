from PyQt5.QtWidgets import QWidget, QVBoxLayout, QLabel, QListWidget, QListWidgetItem, QComboBox, QPushButton
from PyQt5.QtGui import QIcon
import json

class TilesetTagging(QWidget):
    def __init__(self, tileset_images):
        super().__init__()
        self.setWindowTitle("Étiquetage des tuiles")
        self.tileset_images = tileset_images
        self.tags = ["Sol", "Eau", "Arbre", "Maison", "Toit", "Décor", "PNJ"]
        self.layout = QVBoxLayout(self)
        self.list = QListWidget()
        self.layout.addWidget(QLabel("Sélectionnez le type pour chaque tuile :"))
        self.layout.addWidget(self.list)
        self.combos = []
        for i, img in enumerate(tileset_images):
            item = QListWidgetItem(f"Tuile {i}")
            item.setIcon(QIcon(img))
            self.list.addItem(item)
            combo = QComboBox(); combo.addItems(self.tags)
            self.layout.addWidget(combo)
            self.combos.append(combo)
        self.save_btn = QPushButton("Sauvegarder étiquettes")
        self.save_btn.clicked.connect(self.save_tags)
        self.layout.addWidget(self.save_btn)

    def save_tags(self):
        tag_data = {str(i):self.combos[i].currentText() for i in range(len(self.combos))}
        with open("assets/tileset_tags.json", "w") as f:
            json.dump(tag_data, f)
        self.close()