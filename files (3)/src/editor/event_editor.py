from PyQt5.QtWidgets import QWidget, QVBoxLayout, QLabel, QPushButton, QFileDialog, QLineEdit, QTextEdit
import json

class EventEditor(QWidget):
    def __init__(self):
        super().__init__()
        self.layout = QVBoxLayout()
        self.setLayout(self.layout)
        self.label = QLabel("Gestion des événements et scripts")
        self.layout.addWidget(self.label)
        self.event_name_edit = QLineEdit()
        self.event_name_edit.setPlaceholderText("Nom de l'événement")
        self.layout.addWidget(self.event_name_edit)
        self.event_script_edit = QTextEdit()
        self.event_script_edit.setPlaceholderText("Script ou dialogue de l'événement")
        self.layout.addWidget(self.event_script_edit)
        self.save_event_btn = QPushButton("Sauvegarder événement")
        self.save_event_btn.clicked.connect(self.save_event)
        self.layout.addWidget(self.save_event_btn)
        self.load_events_btn = QPushButton("Charger événements (JSON)")
        self.load_events_btn.clicked.connect(self.load_events)
        self.layout.addWidget(self.load_events_btn)

    def save_event(self):
        name = self.event_name_edit.text()
        script = self.event_script_edit.toPlainText()
        # Ici, tu pourrais sauvegarder dans une structure ou un fichier
        self.label.setText(f"Événement '{name}' sauvegardé !")

    def load_events(self):
        file_path, _ = QFileDialog.getOpenFileName(self, "Charger événements JSON", "", "JSON Files (*.json)")
        if file_path:
            try:
                with open(file_path, encoding="utf-8") as f:
                    db = json.load(f)
                self.label.setText(f"Événements chargés : {len(db.get('events', []))}")
            except Exception as e:
                self.label.setText(f"Erreur : {e}")