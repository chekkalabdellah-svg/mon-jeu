from PyQt5.QtWidgets import QWidget, QVBoxLayout, QLabel, QPushButton

class TestRunEditor(QWidget):
    def __init__(self):
        super().__init__()
        self.layout = QVBoxLayout(self)
        self.label = QLabel("Test rapide du jeu")
        self.layout.addWidget(self.label)
        self.test_map_btn = QPushButton("Tester la carte courante")
        self.test_map_btn.clicked.connect(self.test_map)
        self.layout.addWidget(self.test_map_btn)
        self.test_battle_btn = QPushButton("Tester un combat")
        self.test_battle_btn.clicked.connect(self.test_battle)
        self.layout.addWidget(self.test_battle_btn)

    def test_map(self):
        self.label.setText("Simulation de la carte... (exemple)")

    def test_battle(self):
        self.label.setText("Simulation du combat... (exemple)")