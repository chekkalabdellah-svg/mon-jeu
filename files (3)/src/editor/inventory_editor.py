from PyQt5.QtWidgets import QWidget, QVBoxLayout, QLabel, QPushButton, QFileDialog, QLineEdit
import json

class InventoryEditor(QWidget):
    def __init__(self):
        super().__init__()
        self.layout = QVBoxLayout()
        self.setLayout(self.layout)
        self.label = QLabel("Système d’inventaire")
        self.layout.addWidget(self.label)
        self.item_name_edit = QLineEdit()
        self.item_name_edit.setPlaceholderText("Nom de l'objet")
        self.layout.addWidget(self.item_name_edit)
        self.add_item_btn = QPushButton("Ajouter un objet")
        self.add_item_btn.clicked.connect(self.add_item)
        self.layout.addWidget(self.add_item_btn)
        self.load_inventory_btn = QPushButton("Charger inventaire (JSON)")
        self.load_inventory_btn.clicked.connect(self.load_inventory)
        self.layout.addWidget(self.load_inventory_btn)

    def add_item(self):
        name = self.item_name_edit.text()
        self.label.setText(f"Objet '{name}' ajouté à l'inventaire !")

    def load_inventory(self):
        file_path, _ = QFileDialog.getOpenFileName(self, "Charger inventaire JSON", "", "JSON Files (*.json)")
        if file_path:
            try:
                with open(file_path, encoding="utf-8") as f:
                    db = json.load(f)
                self.label.setText(f"Inventaire chargé : {len(db.get('items', []))}")
            except Exception as e:
                self.label.setText(f"Erreur : {e}")