# ==============================
# SAARTHI AI V8 - SETTINGS MANAGER
# ==============================

import json
import os
from core.logger import logger


class SettingsManager:
    def __init__(self):
        self.file_path = "config/settings.json"

        if not os.path.exists(self.file_path):
            self._create_default()

        logger.info("Settings Manager initialized")

    # ==========================
    # LOAD SETTINGS
    # ==========================
    def load(self):
        with open(self.file_path, "r", encoding="utf-8") as f:
            return json.load(f)

    # ==========================
    # SAVE SETTINGS
    # ==========================
    def save(self, data):
        with open(self.file_path, "w", encoding="utf-8") as f:
            json.dump(data, f, indent=4)

    # ==========================
    # GET VALUE
    # ==========================
    def get(self, section, key=None):
        data = self.load()

        if key:
            return data.get(section, {}).get(key)
        return data.get(section)

    # ==========================
    # UPDATE VALUE
    # ==========================
    def update(self, section, key, value):
        data = self.load()

        if section not in data:
            data[section] = {}

        data[section][key] = value

        self.save(data)

        logger.info(f"Setting updated: {section}.{key} = {value}")

    # ==========================
    # RESET SETTINGS
    # ==========================
    def reset(self):
        self._create_default()

    # ==========================
    # DEFAULT CONFIG
    # ==========================
    def _create_default(self):
        default = {
            "app": {
                "name": "Saarthi AI",
                "version": "8.0.0",
                "theme": "dark",
                "language": "en"
            },
            "ai": {
                "default_model": "qwen2.5:1.5b",
                "fast_model": "tinyllama",
                "reasoning_model": "deepseek-r1:1.5b",
                "temperature": 0.7
            },
            "memory": {
                "enabled": True,
                "auto_save": True
            },
            "features": {
                "web_search": True,
                "plugins": True,
                "voice": False,
                "vision": False
            }
        }

        self.save(default)


# Singleton
settings_manager = SettingsManager()