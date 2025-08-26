from PyQt5.QtWidgets import QWidget, QLabel, QVBoxLayout

class SaveLoadEditor(QWidget):
    def __init__(self, db):
        super().__init__()
        layout = QVBoxLayout()
        layout.addWidget(QLabel("Sauvegarde et chargement du projet."))
        self.setLayout(layout)
        # Ajout : export du jeu, importation, gestion des fichiers de sauvegarde.