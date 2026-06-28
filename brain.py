import json, os


class Memory:

    def __init__(self):
        self.file = "memory.json"
        if not os.path.exists(self.file):
            open(self.file, "w").write("[]")

    def _load(self):
        return json.load(open(self.file, "r"))

    def _save(self, data):
        json.dump(data, open(self.file, "w"), indent=4)

    def add(self, key, value):
        data = self._load()
        data.append({"key": key, "value": value})
        self._save(data)

    def recent(self, n=5):
        return self._load()[-n:]