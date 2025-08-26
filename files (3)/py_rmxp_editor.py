import tkinter as tk
from map_editor import MapEditor
from tileset_editor import TilesetEditor
from event_editor import EventEditor
from simulator import Simulator

class MainApp(tk.Tk):
    def __init__(self):
        super().__init__()
        self.title("PyRMXP Editor & Simulator")
        self.geometry("1500x900")
        self.project_path = None

        menubar = tk.Menu(self)
        filemenu = tk.Menu(menubar, tearoff=0)
        filemenu.add_command(label="Ouvrir projet...", command=self.open_project)
        filemenu.add_separator()
        filemenu.add_command(label="Quitter", command=self.quit)
        menubar.add_cascade(label="Fichier", menu=filemenu)
        self.config(menu=menubar)

        self.tabs = tk.Frame(self)
        self.tabs.pack(side="top", fill="x")

        self.btn_map = tk.Button(self.tabs, text="Maps", command=self.show_map_editor)
        self.btn_map.pack(side="left")
        self.btn_event = tk.Button(self.tabs, text="Events", command=self.show_event_editor)
        self.btn_event.pack(side="left")
        self.btn_sim = tk.Button(self.tabs, text="Simulation", command=self.show_simulator)
        self.btn_sim.pack(side="left")

        self.main_frame = tk.Frame(self)
        self.main_frame.pack(fill="both", expand=True)

        self.current_editor = None
        self.tileset_editor = None
        self.map_editor = None

    def open_project(self):
        from tkinter import filedialog, messagebox
        path = filedialog.askdirectory(title="Sélectionnez le dossier du projet Pokémon Essentials")
        if path:
            self.project_path = path
            messagebox.showinfo("Projet chargé", f"Projet chargé depuis {path}")
            self.show_map_editor()

    def show_map_editor(self):
        self.clear_main_frame()
        container = tk.Frame(self.main_frame)
        container.pack(fill="both", expand=True)

        self.tileset_editor = TilesetEditor(container)
        self.tileset_editor.pack(side="right", fill="y")

        self.map_editor = MapEditor(container, self.project_path, tileset_editor=self.tileset_editor)
        self.map_editor.pack(side="left", fill="both", expand=True)

        self.tileset_editor.set_map_editor(self.map_editor)

    def show_event_editor(self):
        self.clear_main_frame()
        self.current_editor = EventEditor(self.main_frame, self.project_path)
        self.current_editor.pack(fill="both", expand=True)

    def show_simulator(self):
        self.clear_main_frame()
        self.current_editor = Simulator(self.main_frame, self.project_path)
        self.current_editor.pack(fill="both", expand=True)

    def clear_main_frame(self):
        for widget in self.main_frame.winfo_children():
            widget.destroy()
        self.current_editor = None
        self.tileset_editor = None
        self.map_editor = None

if __name__ == "__main__":
    app = MainApp()
    app.mainloop()