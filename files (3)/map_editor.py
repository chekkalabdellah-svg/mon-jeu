import tkinter as tk
from tkinter import simpledialog, messagebox
from PIL import Image, ImageTk
import os
from marshal_reader import load_rxdata

class MapEditor(tk.Frame):
    def __init__(self, master, project_path, tileset_editor=None):
        super().__init__(master)
        self.project_path = project_path
        self.tileset_editor = tileset_editor
        self.map_list = []
        self.map_infos = {}
        self.current_map_id = None
        self.tileset_cache = {}
        self.tile_size = 32
        self.selected_tile_idx = None
        self.tile_images = {}
        self.map_data = None

        if project_path:
            self.load_map_list()
            self.create_widgets()

    def load_map_list(self):
        try:
            filepath = os.path.join(self.project_path, "Data", "MapInfos.rxdata")
            self.map_infos = load_rxdata(filepath)
            self.map_list = sorted(self.map_infos.keys())
        except Exception as e:
            self.map_list = []
            self.map_infos = {}

    def create_widgets(self):
        left = tk.Frame(self)
        left.pack(side="left", fill="y")

        self.listbox = tk.Listbox(left)
        for map_id in self.map_list:
            name = self.map_infos[map_id]['data']['name'].decode("utf-8") if 'data' in self.map_infos[map_id] else str(map_id)
            self.listbox.insert("end", f"{map_id} - {name}")
        self.listbox.pack(fill="y")
        self.listbox.bind("<<ListboxSelect>>", self.on_map_select)

        btn_new_map = tk.Button(left, text="Nouvelle map", command=self.create_new_map)
        btn_new_map.pack(pady=6)

        btn_add_warp = tk.Button(left, text="Ajouter un warp", command=self.add_warp_event)
        btn_add_warp.pack(pady=6)

        right = tk.Frame(self)
        right.pack(side="right", fill="both", expand=True)
        self.canvas = tk.Canvas(right, bg="gray")
        self.canvas.pack(fill="both", expand=True)
        self.canvas.bind("<Button-1>", self.on_canvas_click)

    def on_map_select(self, event):
        idx = self.listbox.curselection()
        if idx:
            map_id = self.map_list[idx[0]]
            self.load_map(map_id)

    def load_map(self, map_id):
        self.current_map_id = map_id
        filepath = os.path.join(self.project_path, "Data", f"Map{str(map_id).zfill(3)}.rxdata")
        try:
            self.map_data = load_rxdata(filepath)
            if not isinstance(self.map_data, dict) and self.map_data and 'data' in self.map_data:
                self.map_data = self.map_data['data']
            width = self.map_data['width']
            height = self.map_data['height']
            tileset_id = self.map_data['tileset_id']
            tile_table = self.map_data['data']

            tileset_img = self.load_tileset(tileset_id)
            self.tile_images = self.slice_tileset(tileset_img)

            self.canvas.delete("all")
            for layer in range(3):
                for y in range(height):
                    for x in range(width):
                        tile_idx = tile_table[layer][y][x]
                        tile_img = self.tile_images.get(tile_idx)
                        if tile_img:
                            self.canvas.create_image(
                                x * self.tile_size,
                                y * self.tile_size,
                                image=tile_img,
                                anchor="nw"
                            )
            self.canvas.update()
            if self.tileset_editor:
                self.tileset_editor.show_tileset(tileset_img, self.select_tile)
        except Exception as e:
            self.canvas.delete("all")
            self.canvas.create_text(100, 100, text=f"Erreur: {str(e)}", fill="red")

    def load_tileset(self, tileset_id):
        if tileset_id in self.tileset_cache:
            return self.tileset_cache[tileset_id]
        filename = f"Tileset{str(tileset_id).zfill(3)}.png"
        path = os.path.join(self.project_path, "Graphics", "Tilesets", filename)
        if os.path.exists(path):
            img = Image.open(path)
            self.tileset_cache[tileset_id] = img
            return img
        else:
            return None

    def slice_tileset(self, img):
        images = {}
        if not img: return images
        tiles_w = img.width // self.tile_size
        tiles_h = img.height // self.tile_size
        idx = 0
        for y in range(tiles_h):
            for x in range(tiles_w):
                tile = img.crop((
                    x * self.tile_size,
                    y * self.tile_size,
                    (x + 1) * self.tile_size,
                    (y + 1) * self.tile_size
                ))
                images[idx] = ImageTk.PhotoImage(tile)
                idx += 1
        return images

    def select_tile(self, tile_idx):
        self.selected_tile_idx = tile_idx

    def on_canvas_click(self, event):
        if self.selected_tile_idx is not None and self.map_data:
            x = event.x // self.tile_size
            y = event.y // self.tile_size
            width = self.map_data['width']
            height = self.map_data['height']
            if 0 <= x < width and 0 <= y < height:
                self.map_data['data'][1][y][x] = self.selected_tile_idx
                self.load_map(self.current_map_id)

    def create_new_map(self):
        new_id = max(self.map_list) + 1 if self.map_list else 1
        name = simpledialog.askstring("Nouvelle map", "Nom de la nouvelle map :")
        if not name:
            return
        width, height = 10, 10
        if width <= 0 or height <= 0:
            messagebox.showerror("Erreur", "La taille de la map doit être supérieure à zéro.")
            return
        tileset_id = 1
        tileset_path = os.path.join(self.project_path, "Graphics", "Tilesets", f"Tileset{str(tileset_id).zfill(3)}.png")
        if not os.path.exists(tileset_path):
            messagebox.showerror("Erreur", f"Le tileset {tileset_path} est manquant.")
            return
        data = [[[0 for _ in range(width)] for _ in range(height)] for _ in range(3)]
        map_obj = {
            'width': width,
            'height': height,
            'tileset_id': tileset_id,
            'data': data,
            'events': [],
        }
        path = os.path.join(self.project_path, "Data", f"Map{str(new_id).zfill(3)}.rxdata")
        # Ici : sauvegarde à compléter avec dump_rxdata
        messagebox.showinfo("Nouvelle map", "Map créée (sauvegarde à compléter) !")
        self.map_list.append(new_id)
        self.listbox.insert("end", f"{new_id} - {name}")

    def add_warp_event(self):
        if self.current_map_id is None or not self.map_data:
            messagebox.showwarning("Warp", "Sélectionne d'abord une map.")
            return
        x = simpledialog.askinteger("Warp", "x (case de départ) :")
        y = simpledialog.askinteger("Warp", "y (case de départ) :")
        dest_map = simpledialog.askinteger("Warp", "ID map destination :")
        dest_x = simpledialog.askinteger("Warp", "x destination :")
        dest_y = simpledialog.askinteger("Warp", "y destination :")
        if None in [x, y, dest_map, dest_x, dest_y]:
            return
        event = {
            'type': 'warp',
            'x': x,
            'y': y,
            'to_map': dest_map,
            'to_x': dest_x,
            'to_y': dest_y
        }
        if 'events' not in self.map_data:
            self.map_data['events'] = []
        self.map_data['events'].append(event)
        messagebox.showinfo("Warp", f"Warp ajouté ({x},{y}) → map {dest_map} ({dest_x},{dest_y})")