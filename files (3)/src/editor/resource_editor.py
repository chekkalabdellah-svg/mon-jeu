from PyQt5.QtWidgets import QWidget, QVBoxLayout, QLabel, QPushButton, QFileDialog
from PyQt5.QtGui import QPixmap, QIcon
import os

class ResourceEditor(QWidget):
    def __init__(self):
        super().__init__()
        self.layout = QVBoxLayout(self)
        self.label = QLabel("Import/export de ressources (images, sons, animations)")
        self.layout.addWidget(self.label)
        self.import_img_btn = QPushButton("Importer une image")
        self.import_img_btn.clicked.connect(self.import_image)
        self.layout.addWidget(self.import_img_btn)
        self.import_audio_btn = QPushButton("Importer un son")
        self.import_audio_btn.clicked.connect(self.import_audio)
        self.layout.addWidget(self.import_audio_btn)
        self.export_btn = QPushButton("Exporter toutes les ressources")
        self.export_btn.clicked.connect(self.export_resources)
        self.layout.addWidget(self.export_btn)

    def import_image(self):
        file_path, _ = QFileDialog.getOpenFileName(self, "Importer image", "", "Images (*.png *.jpg *.bmp)")
        if file_path:
            self.label.setText(f"Image importée : {os.path.basename(file_path)}")

    def import_audio(self):
        file_path, _ = QFileDialog.getOpenFileName(self, "Importer audio", "", "Audio (*.mp3 *.wav *.ogg)")
        if file_path:
            self.label.setText(f"Audio importé : {os.path.basename(file_path)}")

    def export_resources(self):
        folder_path = QFileDialog.getExistingDirectory(self, "Choisir dossier d'export")
        if folder_path:
            self.label.setText("Toutes les ressources exportées (exemple)")