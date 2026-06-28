# ==============================
# SAARTHI AI V8 - PLUGIN SYSTEM
# ==============================

import os
import importlib
from core.logger import logger


class PluginManager:
    def __init__(self):
        self.plugins = {}
        self.plugin_folder = "plugins"

        logger.info("Plugin Manager initialized")

    # ==========================
    # LOAD ALL PLUGINS
    # ==========================
    def load_plugins(self):
        logger.info("Loading plugins...")

        for file in os.listdir(self.plugin_folder):
            if file.endswith(".py") and file != "plugin_manager.py":
                module_name = file[:-3]

                try:
                    module = importlib.import_module(f"plugins.{module_name}")

                    if hasattr(module, "register"):
                        self.plugins[module_name] = module.register()

                        logger.info(f"Plugin loaded: {module_name}")

                except Exception as e:
                    logger.error(f"Failed to load plugin {module_name}: {e}")

    # ==========================
    # RUN PLUGIN
    # ==========================
    def run(self, name, *args, **kwargs):

        if name in self.plugins:
            return self.plugins[name](*args, **kwargs)

        return f"Plugin '{name}' not found"


# Singleton
plugin_manager = PluginManager()