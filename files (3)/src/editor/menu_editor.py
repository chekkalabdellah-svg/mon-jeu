from PyQt5.QtWidgets import QWidget, QVBoxLayout, QLabel, QPushButton, QFileDialog, QLineEdit
import json

class MenuEditor(QWidget):
    def __init__(self):
        super().__init__()
        self.layout = QVBoxLayout()
        self.setLayout(self.layout)
        self.label = QLabel("Gestion des menus et UI")
        self.layout.addWidget(self.label)
        self.menu_name_edit = QLineEdit()
        self.menu_name_edit.setPlaceholderText("Nom du menu")
        self.layout.addWidget(self.menu_name_edit)
        self.new_menu_btn = QPushButton("Créer un menu")
        self.new_menu_btn.clicked.connect(self.new_menu)
        self.layout.addWidget(self.new_menu_btn)
        self.load_menus_btn = QPushButton("Charger menus (JSON)")
        self.load_menus_btn.clicked.connect(self.load_menus)
        self.layout.addWidget(self.load_menus_btn)

    def new_menu(self):
        name = self.menu_name_edit.text()
        self.label.setText(f"Menu '{name}' créé !")

    def load_menus(self):
        file_path, _ = QFileDialog.getOpenFileName(self, "Charger menus JSON", "", "JSON Files (*.json)")
        if file_path:
            try:
                with open(file_path, encoding="utf-8") as f:
                    db = json.load(f)
                self.label.setText(f"Menus chargés : {len(db.get('menus', []))}")
            except Exception as e:
                self.label.setText(f"Erreur : {e}")