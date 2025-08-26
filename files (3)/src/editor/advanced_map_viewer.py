from PyQt5.QtWidgets import QWidget, QVBoxLayout, QGraphicsView, QGraphicsScene, QPushButton
from PyQt5.QtCore import Qt

class AdvancedMapViewer(QWidget):
    def __init__(self):
        super().__init__()
        self.layout = QVBoxLayout(self)
        self.scene = QGraphicsScene()
        self.view = QGraphicsView(self.scene)
        self.view.setDragMode(QGraphicsView.ScrollHandDrag)
        self.layout.addWidget(self.view)
        self.zoom_in_btn = QPushButton("Zoom +")
        self.zoom_in_btn.clicked.connect(self.zoom_in)
        self.layout.addWidget(self.zoom_in_btn)
        self.zoom_out_btn = QPushButton("Zoom -")
        self.zoom_out_btn.clicked.connect(self.zoom_out)
        self.layout.addWidget(self.zoom_out_btn)
        self.show_grid_btn = QPushButton("Afficher/Masquer grille")
        self.show_grid_btn.clicked.connect(self.toggle_grid)
        self.layout.addWidget(self.show_grid_btn)
        self.grid_visible = False

    def zoom_in(self):
        self.view.scale(1.2, 1.2)

    def zoom_out(self):
        self.view.scale(0.8, 0.8)

    def toggle_grid(self):
        self.grid_visible = not self.grid_visible
        # Ici, tu peux ajouter/retirer la grille sur le scene