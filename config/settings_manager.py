"""
Saarthi AI V8
config/settings_manager.py
"""

import json
from pathlib import Path

CONFIG_FILE = Path("config/settings.json")


class SettingsManager:
    def __init__(self):
        self.settings = self.load()

    def load(self):
        try:
            if not CONFIG_FILE.exists():
                return {}

            with open(CONFIG_FILE, "r", encoding="utf-8") as f:
                return json.load(f)

        except Exception:
            return {}

    def save(self):
        try:
            with open(CONFIG_FILE, "w", encoding="utf-8") as f:
                json.dump(self.settings, f, indent=4)
        except Exception as e:
            print("Settings save error:", e)

    def get(self, key, default=None):
        keys = key.split(".")
        value = self.settings

        for k in keys:
            if isinstance(value, dict):
                value = value.get(k)
            else:
                return default

        return value if value is not None else default

    def set(self, key, value):
        self.settings[key] = value
        self.save()


settings_manager = SettingsManager()