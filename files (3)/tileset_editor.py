import tkinter as tk
from PIL import Image, ImageTk

class TilesetEditor(tk.Frame):
    def __init__(self, master):
        super().__init__(master)
        self.tile_size = 32
        self.tile_images = {}
        self.selected_tile_idx = None
        self.callback = None
        self.map_editor = None
        self.canvas = tk.Canvas(self, bg="white", width=256, height=512)
        self.canvas.pack(fill="both", expand=True)
        self.canvas.bind("<Button-1>", self.on_click)

    def show_tileset(self, img, select_tile_callback):
        self.callback = select_tile_callback
        self.canvas.delete("all")
        self.tile_images = {}
        if not img: return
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
                tkimg = ImageTk.PhotoImage(tile)
                self.tile_images[idx] = tkimg
                self.canvas.create_image(
                    x * self.tile_size,
                    y * self.tile_size,
                    image=tkimg,
                    anchor="nw"
                )
                idx += 1

    def on_click(self, event):
        x = event.x // self.tile_size
        y = event.y // self.tile_size
        tiles_w = self.canvas.winfo_width() // self.tile_size
        idx = y * tiles_w + x
        if idx in self.tile_images:
            self.selected_tile_idx = idx
            if self.callback:
                self.callback(idx)
            if self.map_editor:
                self.map_editor.selected_tile_idx = idx

    def set_map_editor(self, map_editor):
        self.map_editor = map_editor