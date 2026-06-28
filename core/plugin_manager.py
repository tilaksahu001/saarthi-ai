import importlib
import os


class PluginManager:

    def __init__(self):
        self.plugins = {}
        self.load_plugins()

    # ---------------- LOAD ALL PLUGINS ----------------
    def load_plugins(self):

        folder = "plugins"

        for file in os.listdir(folder):

            if file.endswith(".py"):

                name = file[:-3]

                module = importlib.import_module(f"plugins.{name}")

                if hasattr(module, "run"):
                    self.plugins[name] = module.run

        print(f"[PLUGIN LOADED] {list(self.plugins.keys())}")

    # ---------------- EXECUTE PLUGIN ----------------
    def execute(self, name, input_text):

        if name in self.plugins:
            return self.plugins[name](input_text)

        return "Plugin not found"

    # ---------------- LIST PLUGINS ----------------
    def list_plugins(self):

        return list(self.plugins.keys())