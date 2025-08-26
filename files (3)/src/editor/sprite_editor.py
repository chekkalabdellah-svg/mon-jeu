from PyQt5.QtWidgets import QWidget, QVBoxLayout, QLabel, QPushButton, QFileDialog, QGraphicsView, QGraphicsScene
from PyQt5.QtGui import QPixmap
import json

class SpriteEditor(QWidget):
    def __init__(self):
        super().__init__()
        self.layout = QVBoxLayout()
        self.setLayout(self.layout)
        self.label = QLabel("Gestion des sprites")
        self.layout.addWidget(self.label)
        self.sprite_label = QLabel("Aucun sprite chargé")
        self.layout.addWidget(self.sprite_label)
        self.sprite_view = QGraphicsView()
        self.sprite_scene = QGraphicsScene()
        self.sprite_view.setScene(self.sprite_scene)
        self.layout.addWidget(self.sprite_view)
        self.load_sprite_btn = QPushButton("Charger sprite (image)")
        self.load_sprite_btn.clicked.connect(self.load_sprite)
        self.layout.addWidget(self.load_sprite_btn)
        self.load_sprite_json_btn = QPushButton("Charger sprites (JSON)")
        self.load_sprite_json_btn.clicked.connect(self.load_sprite_json)
        self.layout.addWidget(self.load_sprite_json_btn)
        self.new_sprite_btn = QPushButton("Créer un nouveau sprite")
        self.new_sprite_btn.clicked.connect(self.new_sprite)
        self.layout.addWidget(self.new_sprite_btn)

    def load_sprite(self):
        file_path, _ = QFileDialog.getOpenFileName(self, "Charger sprite", "", "Images (*.png *.jpg *.bmp)")
        if file_path:
            pixmap = QPixmap(file_path)
            self.sprite_scene.clear()
            self.sprite_scene.addPixmap(pixmap)
            self.sprite_label.setText(f"Sprite chargé : {file_path}")

    def load_sprite_json(self):
        file_path, _ = QFileDialog.getOpenFileName(self, "Charger sprites JSON", "", "JSON Files (*.json)")
        if file_path:
            try:
                with open(file_path, encoding="utf-8") as f:
                    db = json.load(f)
                self.sprite_label.setText(f"Sprites chargés : {len(db.get('sprites', []))}")
            except Exception as e:
                self.sprite_label.setText(f"Erreur : {e}")

    def new_sprite(self):
        self.sprite_label.setText("Nouveau sprite créé ! Modifie-le ou charge une image.")