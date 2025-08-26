import tkinter as tk

class EventEditor(tk.Frame):
    def __init__(self, master, project_path):
        super().__init__(master)
        self.project_path = project_path
        self.create_widgets()

    def create_widgets(self):
        lbl = tk.Label(self, text="Éditeur d’événements", font=("Arial", 16))
        lbl.pack()
        # À compléter : affichage, édition, ajout/suppression d’événements