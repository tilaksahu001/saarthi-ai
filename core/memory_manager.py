import json
import os
from datetime import datetime


class MemoryManager:

    def __init__(self):
        self._cache = []
        self._loaded = False
        self.file = "memory/memory.json"
        os.makedirs("memory", exist_ok=True)

        if not os.path.exists(self.file):
            with open(self.file, "w") as f:
                json.dump([], f)

    def _load(self):

    if self._loaded:
        return self._cache

    with open(self.file, "r", encoding="utf-8") as f:
        self._cache = json.load(f)

    self._loaded = True
    return self._cache

    def _save(self, data):

    self._cache = data
    self._loaded = True

    with open(self.file, "w", encoding="utf-8") as f:
        json.dump(data, f, indent=4)

    def add_memory(self, key, value, category="general"):

        data = self._load()

        data.append({
            "key": key,
            "value": value,
            "category": category,
            "timestamp": datetime.now().isoformat()
        })

        self._save(data)

    def search_memory(self, query: str):

        data = self._load()
        results = []

        query = query.lower()

        for item in data:

            if query in item["key"].lower() or query in item["value"].lower():
                results.append(item)

        return results

    def get_recent(self, limit=6):

        data = self._load()
        return data[-limit:]

    def get_all_memory(self):
        return self._load()


memory_manager = MemoryManager()