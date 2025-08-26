from PyQt5.QtWidgets import QWidget, QVBoxLayout, QLabel, QPushButton, QFileDialog, QLineEdit, QTextEdit
import json

class QuestEditor(QWidget):
    def __init__(self):
        super().__init__()
        self.layout = QVBoxLayout()
        self.setLayout(self.layout)
        self.label = QLabel("Création et gestion des quêtes")
        self.layout.addWidget(self.label)
        self.quest_name_edit = QLineEdit()
        self.quest_name_edit.setPlaceholderText("Nom de la quête")
        self.layout.addWidget(self.quest_name_edit)
        self.quest_desc_edit = QTextEdit()
        self.quest_desc_edit.setPlaceholderText("Description/objectif")
        self.layout.addWidget(self.quest_desc_edit)
        self.save_quest_btn = QPushButton("Sauvegarder quête")
        self.save_quest_btn.clicked.connect(self.save_quest)
        self.layout.addWidget(self.save_quest_btn)
        self.load_quests_btn = QPushButton("Charger quêtes (JSON)")
        self.load_quests_btn.clicked.connect(self.load_quests)
        self.layout.addWidget(self.load_quests_btn)

    def save_quest(self):
        name = self.quest_name_edit.text()
        desc = self.quest_desc_edit.toPlainText()
        self.label.setText(f"Quête '{name}' sauvegardée !")

    def load_quests(self):
        file_path, _ = QFileDialog.getOpenFileName(self, "Charger quêtes JSON", "", "JSON Files (*.json)")
        if file_path:
            try:
                with open(file_path, encoding="utf-8") as f:
                    db = json.load(f)
                self.label.setText(f"Quêtes chargées : {len(db.get('quests', []))}")
            except Exception as e:
                self.label.setText(f"Erreur : {e}")