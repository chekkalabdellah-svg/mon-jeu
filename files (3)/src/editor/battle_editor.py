from PyQt5.QtWidgets import QWidget, QVBoxLayout, QLabel, QPushButton, QFileDialog, QLineEdit
import json

class BattleEditor(QWidget):
    def __init__(self):
        super().__init__()
        self.layout = QVBoxLayout()
        self.setLayout(self.layout)
        self.label = QLabel("Système de combat")
        self.layout.addWidget(self.label)
        self.pokemon1_edit = QLineEdit()
        self.pokemon1_edit.setPlaceholderText("Nom du Pokémon 1")
        self.layout.addWidget(self.pokemon1_edit)
        self.pokemon2_edit = QLineEdit()
        self.pokemon2_edit.setPlaceholderText("Nom du Pokémon 2")
        self.layout.addWidget(self.pokemon2_edit)
        self.simulate_btn = QPushButton("Simuler le combat (exemple)")
        self.simulate_btn.clicked.connect(self.simulate_battle)
        self.layout.addWidget(self.simulate_btn)
        self.load_battle_btn = QPushButton("Charger données de combat (JSON)")
        self.load_battle_btn.clicked.connect(self.load_battle)
        self.layout.addWidget(self.load_battle_btn)

    def simulate_battle(self):
        poke1 = self.pokemon1_edit.text()
        poke2 = self.pokemon2_edit.text()
        self.label.setText(f"Simulation : {poke1} vs {poke2} (résultat fictif)")

    def load_battle(self):
        file_path, _ = QFileDialog.getOpenFileName(self, "Charger combat JSON", "", "JSON Files (*.json)")
        if file_path:
            try:
                with open(file_path, encoding="utf-8") as f:
                    db = json.load(f)
                self.label.setText(f"Combats chargés : {len(db.get('battles', []))}")
            except Exception as e:
                self.label.setText(f"Erreur : {e}")