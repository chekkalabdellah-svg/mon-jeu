from PyQt5.QtWidgets import (
    QWidget, QVBoxLayout, QPushButton, QDialog, QFormLayout, QSpinBox, QCheckBox, QComboBox, QDialogButtonBox, QLabel
)
import json
from editor.procedural_generator_logic import generate_city

class ProceduralGenerator(QWidget):
    def __init__(self, parent_editor):
        super().__init__()
        self.parent_editor = parent_editor
        layout = QVBoxLayout(self)
        layout.addWidget(QLabel("Génération procédurale de carte"))
        # Boutons pour chaque type
        self.btns = {}
        for zone in ["Ville", "Route", "Forêt", "Caverne", "Lac/Rivière"]:
            btn = QPushButton(zone)
            btn.clicked.connect(lambda checked, z=zone: self.open_params(z))
            layout.addWidget(btn)
            self.btns[zone] = btn

    def open_params(self, zone_type):
        dlg = QDialog(self)
        dlg.setWindowTitle(f"Générer une {zone_type}")
        form = QFormLayout(dlg)
        params = {}

        if zone_type == "Ville":
            params["maisons"] = QSpinBox(); params["maisons"].setRange(1, 20); params["maisons"].setValue(6)
            params["centre_pokemon"] = QCheckBox(); params["centre_pokemon"].setChecked(True)
            params["boutique"] = QCheckBox(); params["boutique"].setChecked(True)
            params["arene"] = QCheckBox()
            params["pnj"] = QSpinBox(); params["pnj"].setRange(0, 20); params["pnj"].setValue(8)
            params["style"] = QComboBox(); params["style"].addItems(["Petite", "Moyenne", "Grande"])
            form.addRow("Nombre de maisons", params["maisons"])
            form.addRow("Centre Pokémon", params["centre_pokemon"])
            form.addRow("Boutique", params["boutique"])
            form.addRow("Arène", params["arene"])
            form.addRow("Nombre de PNJ", params["pnj"])
            form.addRow("Style de ville", params["style"])
        # Ajoute ici d'autres formulaires pour Route, Forêt, etc.

        box = QDialogButtonBox(QDialogButtonBox.Ok | QDialogButtonBox.Cancel)
        form.addRow(box)
        box.accepted.connect(dlg.accept)
        box.rejected.connect(dlg.reject)
        if dlg.exec_() == QDialog.Accepted:
            values = {k:v.value() if isinstance(v, QSpinBox) else v.isChecked() if isinstance(v, QCheckBox) else v.currentText() if isinstance(v, QComboBox) else None for k,v in params.items()}
            self.parent_editor.generate_zone(zone_type, values)