import json
import os

class DatabaseLoader:
    def __init__(self):
        self.data = {}

    def load(self, name, path):
        try:
            with open(path, encoding="utf-8") as f:
                self.data[name] = json.load(f)
        except Exception as e:
            print(f"Erreur de chargement {name}: {e}")

    def load_all(self, folder):
        for filename in os.listdir(folder):
            if filename.endswith(".json"):
                self.load(filename[:-5], os.path.join(folder, filename))

    def get(self, name):
        return self.data.get(name, {})