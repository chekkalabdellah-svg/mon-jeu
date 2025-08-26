from PyQt5.QtWidgets import QMainWindow, QTabWidget
from editor.map_editor import MapEditor

class MainWindow(QMainWindow):
    def __init__(self):
        super().__init__()
        self.setWindowTitle("Éditeur Pokémon avancé")
        self.tabs = QTabWidget()
        self.setCentralWidget(self.tabs)
        self.map_editor = MapEditor()
        self.tabs.addTab(self.map_editor, "Cartes")
        # Si tu veux un onglet séparé pour le générateur procédural, décommente ci-dessous :
        # from editor.map_editor import GeneratorDialog
        # self.tabs.addTab(GeneratorDialog(self.map_editor), "Générateur procédural")