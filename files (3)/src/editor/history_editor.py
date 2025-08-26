from PyQt5.QtWidgets import QWidget, QVBoxLayout, QLabel, QPushButton

class HistoryEditor(QWidget):
    def __init__(self):
        super().__init__()
        self.layout = QVBoxLayout(self)
        self.label = QLabel("Historique (Annuler/Rétablir)")
        self.layout.addWidget(self.label)
        self.undo_btn = QPushButton("Annuler")
        self.undo_btn.clicked.connect(self.undo)
        self.layout.addWidget(self.undo_btn)
        self.redo_btn = QPushButton("Rétablir")
        self.redo_btn.clicked.connect(self.redo)
        self.layout.addWidget(self.redo_btn)

    def undo(self):
        self.label.setText("Action annulée (exemple)")

    def redo(self):
        self.label.setText("Action rétablie (exemple)")