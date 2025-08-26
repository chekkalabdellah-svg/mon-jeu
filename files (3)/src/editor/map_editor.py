from PyQt5.QtWidgets import (
    QWidget, QHBoxLayout, QVBoxLayout, QLabel, QPushButton, QFileDialog,
    QGraphicsView, QGraphicsScene, QListWidget, QListWidgetItem, QInputDialog,
    QComboBox, QLineEdit, QTextEdit, QMessageBox, QToolBar, QAction, QDialog,
    QFormLayout, QSpinBox, QCheckBox, QDialogButtonBox
)
from PyQt5.QtGui import QPixmap, QIcon, QMouseEvent, QCursor
from PyQt5.QtCore import Qt
import json
import random

# --- Générateur procédural logique (ville)
def generate_city(params, tileset_tags, width=20, height=20):
    def pick(tag): return [int(i) for i, t in tileset_tags.items() if t == tag]
    sol = random.choice(pick("Sol") or [0])
    route = random.choice(pick("Sol") or [0])
    maison = random.choice(pick("Maison") or [0])
    centre = random.choice(pick("Maison") or [0])
    boutique = random.choice(pick("Maison") or [0])

    map_data = [[sol for _ in range(width)] for _ in range(height)]
    for y in range(height):
        map_data[y][width//2] = route
    houses = []
    for i in range(params.get("maisons", 6)):
        y = 3 + i*2
        side = -1 if i%2==0 else 1
        x = width//2 + side*3
        map_data[y][x] = maison
        houses.append((x,y))
    if params.get("centre_pokemon"):
        map_data[height//2][width//2] = centre
    if params.get("boutique"):
        map_data[height//2+2][width//2] = boutique
    pnjs = []
    for i in range(params.get("pnj", 8)):
        y = random.randint(1, height-2)
        x = random.choice([width//2, width//2+3, width//2-3])
        pnjs.append((x,y))
    return {
        "map_data": map_data,
        "houses": houses,
        "centre": (width//2, height//2) if params.get("centre_pokemon") else None,
        "boutique": (width//2, height//2+2) if params.get("boutique") else None,
        "pnjs": pnjs
    }

# --- Étiquetage intelligent des tilesets
class TilesetTagging(QWidget):
    def __init__(self, tileset_images):
        super().__init__()
        self.setWindowTitle("Étiquetage des tuiles")
        self.tileset_images = tileset_images
        self.tags = ["Sol", "Eau", "Arbre", "Maison", "Toit", "Décor", "PNJ"]
        self.layout = QVBoxLayout(self)
        self.list = QListWidget()
        self.layout.addWidget(QLabel("Sélectionnez le type pour chaque tuil :"))
        self.layout.addWidget(self.list)
        self.combos = []
        for i, img in enumerate(tileset_images):
            item = QListWidgetItem(f"Tuile {i}")
            item.setIcon(QIcon(img))
            self.list.addItem(item)
            combo = QComboBox(); combo.addItems(self.tags)
            self.layout.addWidget(combo)
            self.combos.append(combo)
        self.save_btn = QPushButton("Sauvegarder étiquettes")
        self.save_btn.clicked.connect(self.save_tags)
        self.layout.addWidget(self.save_btn)

    def save_tags(self):
        tag_data = {str(i):self.combos[i].currentText() for i in range(len(self.combos))}
        with open("assets/tileset_tags.json", "w") as f:
            json.dump(tag_data, f)
        self.close()

# --- Générateur procédural UI
class GeneratorDialog(QDialog):
    def __init__(self, parent_editor):
        super().__init__(parent_editor)
        self.parent_editor = parent_editor
        self.setWindowTitle("Génération procédurale")
        self.setMinimumWidth(300)
        layout = QVBoxLayout(self)
        for zone in ["Ville", "Route", "Forêt", "Caverne", "Lac/Rivière"]:
            btn = QPushButton(zone)
            btn.clicked.connect(lambda checked, z=zone: self.open_params(z))
            layout.addWidget(btn)
        self.setLayout(layout)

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
            dlg.done(0)

# --- Editeur de carte principal
TILE_SIZE = 32
LAYER_TYPES = ["Sol", "Objets", "Événements"]
DRAW_TOOLS = ["Pinceau", "Rectangle", "Remplissage", "Gomme"]
TOOL_ICONS = {
    "Pinceau": "🖌️",
    "Rectangle": "⬛",
    "Remplissage": "🪣",
    "Gomme": "🧽"
}

class MapEditor(QWidget):
    def __init__(self):
        super().__init__()
        self.setWindowTitle("Éditeur de Carte Pokémon")
        self.layout = QHBoxLayout(self)

        # Panneau Tileset
        self.tileset_panel = QVBoxLayout()
        self.tileset_label = QLabel("Tileset")
        self.tileset_panel.addWidget(self.tileset_label)
        self.tileset_list = QListWidget()
        self.tileset_panel.addWidget(self.tileset_list)
        self.load_tileset_btn = QPushButton("Charger un tileset")
        self.load_tileset_btn.clicked.connect(self.load_tileset)
        self.tileset_panel.addWidget(self.load_tileset_btn)
        self.tag_tileset_btn = QPushButton("Étiqueter les tuiles")
        self.tag_tileset_btn.clicked.connect(self.open_tileset_tagging)
        self.tileset_panel.addWidget(self.tag_tileset_btn)

        self.layer_combo = QComboBox()
        self.layer_combo.addItems(LAYER_TYPES)
        self.layer_combo.currentIndexChanged.connect(self.change_layer)
        self.tileset_panel.addWidget(QLabel("Couche à éditer :"))
        self.tileset_panel.addWidget(self.layer_combo)

        self.toolbar = QToolBar("Outils de dessin")
        self.tool_actions = {}
        for tool in DRAW_TOOLS:
            act = QAction(TOOL_ICONS[tool] + " " + tool, self)
            act.setCheckable(True)
            act.triggered.connect(lambda checked, t=tool: self.select_tool(t))
            self.toolbar.addAction(act)
            self.tool_actions[tool] = act
        self.tool_actions["Pinceau"].setChecked(True)
        self.current_tool = "Pinceau"
        self.tileset_panel.addWidget(self.toolbar)

        self.gen_btn = QPushButton("Génération procédurale")
        self.gen_btn.clicked.connect(self.open_generator_dialog)
        self.tileset_panel.addWidget(self.gen_btn)

        # Carte centrale
        self.map_panel = QVBoxLayout()
        self.map_label = QLabel("Carte")
        self.map_panel.addWidget(self.map_label)
        self.map_scene = QGraphicsScene()
        self.map_view = QGraphicsView(self.map_scene)
        self.map_view.setFixedSize(33*TILE_SIZE, 20*TILE_SIZE)
        self.map_panel.addWidget(self.map_view)
        self.create_map_btn = QPushButton("Nouvelle carte")
        self.create_map_btn.clicked.connect(self.create_map)
        self.map_panel.addWidget(self.create_map_btn)

        # Sprites/Events
        self.sprite_panel = QVBoxLayout()
        self.sprite_label = QLabel("Sprites & Événements")
        self.sprite_panel.addWidget(self.sprite_label)
        self.sprite_list = QListWidget()
        self.sprite_panel.addWidget(self.sprite_list)
        self.load_sprite_btn = QPushButton("Charger sprites")
        self.load_sprite_btn.clicked.connect(self.load_sprites)
        self.sprite_panel.addWidget(self.load_sprite_btn)

        self.layout.addLayout(self.tileset_panel)
        self.layout.addLayout(self.map_panel)
        self.layout.addLayout(self.sprite_panel)

        # Données internes
        self.tileset_images = []
        self.selected_tile_index = None
        self.layers = {}  # "Sol", "Objets", "Événements" : [[int]]
        self.current_layer = "Sol"
        self.sprites = []
        self.selected_sprite_index = None
        self.events = {}  # {(x, y): {"name": str, "sprite_index": int, "script": str}}
        self.mouse_down = False
        self.rect_start = None

        self.map_view.setMouseTracking(True)
        self.map_view.viewport().installEventFilter(self)

    def select_tool(self, tool):
        self.current_tool = tool
        for t, act in self.tool_actions.items():
            act.setChecked(t == tool)
        if tool == "Gomme":
            self.map_view.setCursor(QCursor(Qt.PointingHandCursor))
        else:
            self.map_view.setCursor(QCursor(Qt.CrossCursor))

    def load_tileset(self):
        file_path, _ = QFileDialog.getOpenFileName(self, "Charger tileset", "", "Images (*.png *.jpg *.bmp)")
        if file_path:
            pixmap = QPixmap(file_path)
            self.tileset_images.clear()
            self.tileset_list.clear()
            for i in range(pixmap.width() // TILE_SIZE):
                tile = pixmap.copy(i*TILE_SIZE, 0, TILE_SIZE, TILE_SIZE)
                self.tileset_images.append(tile)
                item = QListWidgetItem(f"Tile {i}")
                item.setIcon(QIcon(tile))
                self.tileset_list.addItem(item)
            self.tileset_list.currentRowChanged.connect(self.select_tile)
            self.tileset_label.setText(f"Tileset chargé ({len(self.tileset_images)} tiles)")

    def select_tile(self, index):
        self.selected_tile_index = index

    def change_layer(self, idx):
        self.current_layer = LAYER_TYPES[idx]
        self.refresh_map()

    def create_map(self):
        width, ok = QInputDialog.getInt(self, "Largeur carte", "Nb de tiles (largeur) :", 33, 5, 100)
        height, ok2 = QInputDialog.getInt(self, "Hauteur carte", "Nb de tiles (hauteur) :", 20, 5, 100)
        if ok and ok2:
            for layer in LAYER_TYPES:
                self.layers[layer] = [[-1 for _ in range(width)] for _ in range(height)]
            self.events = {}
            self.refresh_map()

    def refresh_map(self):
        self.map_scene.clear()
        for layer in ["Sol", "Objets"]:
            for y, row in enumerate(self.layers[layer]):
                for x, tile_index in enumerate(row):
                    if tile_index != -1 and tile_index < len(self.tileset_images):
                        tile_pixmap = self.tileset_images[tile_index]
                        self.map_scene.addPixmap(tile_pixmap).setPos(x*TILE_SIZE, y*TILE_SIZE)
        width = len(self.layers["Sol"][0]) if self.layers and "Sol" in self.layers else 33
        height = len(self.layers["Sol"]) if self.layers and "Sol" in self.layers else 20
        for y in range(height):
            for x in range(width):
                self.map_scene.addRect(x*TILE_SIZE, y*TILE_SIZE, TILE_SIZE, TILE_SIZE)
        for (x, y), event in self.events.items():
            sprite_index = event.get("sprite_index")
            if sprite_index is not None and sprite_index < len(self.sprites):
                sprite_pixmap = self.sprites[sprite_index]
                item = self.map_scene.addPixmap(sprite_pixmap.scaled(TILE_SIZE, TILE_SIZE))
                item.setPos(x*TILE_SIZE, y*TILE_SIZE)
                item.setData(0, (x, y))

    def eventFilter(self, source, event):
        if source is self.map_view.viewport():
            if event.type() == QMouseEvent.MouseButtonPress:
                self.mouse_down = True
                pos = self.map_view.mapToScene(event.pos())
                x = int(pos.x() // TILE_SIZE)
                y = int(pos.y() // TILE_SIZE)
                if self.current_tool == "Pinceau":
                    self.paint_tile(x, y)
                elif self.current_tool == "Gomme":
                    self.erase_tile(x, y)
                elif self.current_tool == "Rectangle":
                    self.rect_start = (x, y)
                elif self.current_tool == "Remplissage":
                    self.fill_tile(x, y)
                return True
            elif event.type() == QMouseEvent.MouseButtonRelease:
                self.mouse_down = False
                pos = self.map_view.mapToScene(event.pos())
                x = int(pos.x() // TILE_SIZE)
                y = int(pos.y() // TILE_SIZE)
                if self.current_tool == "Rectangle" and self.rect_start:
                    self.rectangle_fill(self.rect_start, (x, y))
                    self.rect_start = None
                return True
            elif event.type() == QMouseEvent.MouseMove:
                if self.mouse_down and self.current_tool == "Pinceau":
                    pos = self.map_view.mapToScene(event.pos())
                    x = int(pos.x() // TILE_SIZE)
                    y = int(pos.y() // TILE_SIZE)
                    self.paint_tile(x, y)
                elif self.mouse_down and self.current_tool == "Gomme":
                    pos = self.map_view.mapToScene(event.pos())
                    x = int(pos.x() // TILE_SIZE)
                    y = int(pos.y() // TILE_SIZE)
                    self.erase_tile(x, y)
                return True
        return super().eventFilter(source, event)

    def paint_tile(self, x, y):
        if self.current_layer in ["Sol", "Objets"]:
            if self.selected_tile_index is not None:
                if 0 <= y < len(self.layers[self.current_layer]) and 0 <= x < len(self.layers[self.current_layer][0]):
                    self.layers[self.current_layer][y][x] = self.selected_tile_index
                    self.refresh_map()
        elif self.current_layer == "Événements":
            if self.selected_sprite_index is not None:
                self.events[(x, y)] = {
                    "name": "",
                    "sprite_index": self.selected_sprite_index,
                    "script": ""
                }
                self.refresh_map()
                self.edit_event(x, y)

    def erase_tile(self, x, y):
        if self.current_layer in ["Sol", "Objets"]:
            if 0 <= y < len(self.layers[self.current_layer]) and 0 <= x < len(self.layers[self.current_layer][0]):
                self.layers[self.current_layer][y][x] = -1
                self.refresh_map()
        elif self.current_layer == "Événements":
            if (x, y) in self.events:
                del self.events[(x, y)]
                self.refresh_map()

    def rectangle_fill(self, start, end):
        if self.selected_tile_index is None and self.current_layer != "Événements": return
        x1, y1 = start
        x2, y2 = end
        x_min, x_max = min(x1, x2), max(x1, x2)
        y_min, y_max = min(y1, y2), max(y1, y2)
        for y in range(y_min, y_max+1):
            for x in range(x_min, x_max+1):
                if self.current_layer in ["Sol", "Objets"]:
                    if 0 <= y < len(self.layers[self.current_layer]) and 0 <= x < len(self.layers[self.current_layer][0]):
                        self.layers[self.current_layer][y][x] = self.selected_tile_index
                elif self.current_layer == "Événements" and self.selected_sprite_index is not None:
                    self.events[(x, y)] = {
                        "name": "",
                        "sprite_index": self.selected_sprite_index,
                        "script": ""
                    }
        self.refresh_map()

    def fill_tile(self, x, y):
        if self.current_layer not in ["Sol", "Objets"]: return
        width = len(self.layers[self.current_layer][0])
        height = len(self.layers[self.current_layer])
        target = self.layers[self.current_layer][y][x]
        new_tile = self.selected_tile_index
        if target == new_tile or new_tile is None:
            return
        def flood(x, y):
            if not (0 <= x < width and 0 <= y < height): return
            if self.layers[self.current_layer][y][x] != target: return
            self.layers[self.current_layer][y][x] = new_tile
            flood(x+1, y)
            flood(x-1, y)
            flood(x, y+1)
            flood(x, y-1)
        flood(x, y)
        self.refresh_map()

    def edit_event(self, x, y):
        event_data = self.events.get((x, y), {})
        dlg = QMessageBox(self)
        dlg.setWindowTitle("Éditer l'événement")
        dlg.setText("Modifier l'événement du sprite sur la carte.")
        name_edit = QLineEdit(event_data.get("name", ""))
        script_edit = QTextEdit(event_data.get("script", ""))
        dlg.layout().addWidget(QLabel("Nom de l'événement :"))
        dlg.layout().addWidget(name_edit)
        dlg.layout().addWidget(QLabel("Script/Dialogue :"))
        dlg.layout().addWidget(script_edit)
        del_btn = QPushButton("Supprimer cet événement")
        def del_event():
            del self.events[(x, y)]
            self.refresh_map()
            dlg.done(0)
        del_btn.clicked.connect(del_event)
        dlg.layout().addWidget(del_btn)
        ok_btn = QPushButton("Sauvegarder")
        def save_event():
            self.events[(x, y)] = {
                "name": name_edit.text(),
                "sprite_index": event_data.get("sprite_index"),
                "script": script_edit.toPlainText()
            }
            self.refresh_map()
            dlg.done(0)
        ok_btn.clicked.connect(save_event)
        dlg.layout().addWidget(ok_btn)
        dlg.exec_()

    def load_sprites(self):
        files, _ = QFileDialog.getOpenFileNames(self, "Charger sprites", "", "Images (*.png *.jpg *.bmp)")
        if files:
            self.sprites.clear()
            self.sprite_list.clear()
            for file_path in files:
                pixmap = QPixmap(file_path)
                self.sprites.append(pixmap)
                item = QListWidgetItem(file_path.split("/")[-1])
                item.setIcon(QIcon(pixmap.scaled(32, 32)))
                self.sprite_list.addItem(item)
            self.sprite_list.currentRowChanged.connect(self.select_sprite)
            self.sprite_label.setText(f"{len(self.sprites)} sprites chargés")

    def select_sprite(self, index):
        self.selected_sprite_index = index

    # --- Étiquetage intelligent
    def open_tileset_tagging(self):
        dlg = TilesetTagging(self.tileset_images)
        dlg.setWindowModality(Qt.ApplicationModal)
        dlg.show()

    # --- Générateur procédural
    def open_generator_dialog(self):
        dlg = GeneratorDialog(self)
        dlg.exec_()

    def generate_zone(self, zone_type, params):
        try:
            with open("assets/tileset_tags.json") as f:
                tags = json.load(f)
        except Exception:
            QMessageBox.warning(self, "Erreur", "Veuillez d'abord étiqueter votre tileset.")
            return
        if zone_type == "Ville":
            data = generate_city(params, tags, width=20, height=20)
            self.layers["Sol"] = data["map_data"]
            for (x, y) in data.get("houses", []):
                self.layers["Objets"][y][x] = tags.get(str(x), -1)
            if data.get("centre"):
                x, y = data["centre"]
                self.layers["Objets"][y][x] = tags.get(str(x), -1)
            if data.get("boutique"):
                x, y = data["boutique"]
                self.layers["Objets"][y][x] = tags.get(str(x), -1)
            for (x, y) in data.get("pnjs", []):
                self.events[(x, y)] = {"name": "PNJ", "sprite_index": 0, "script": ""}
            self.refresh_map()