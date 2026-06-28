import json
import os
from datetime import datetime


class Memory:

    def __init__(self):
        self.file = "memory.json"

        if not os.path.exists(self.file):
            with open(self.file, "w") as f:
                json.dump([], f)

    def _load(self):
        return json.load(open(self.file, "r"))

    def _save(self, data):
        json.dump(data, open(self.file, "w"), indent=4)

    # ---------------- BASIC MEMORY ----------------
    def add(self, key, value, tag="general", score=1):

        data = self._load()

        data.append({
            "key": key,
            "value": value,
            "tag": tag,
            "score": score,   # ⭐ learning weight
            "time": str(datetime.now())
        })

        self._save(data)

    # ---------------- SMART SEARCH ----------------
    def search(self, query: str):

        data = self._load()
        query = query.lower()

        results = []

        for item in data:
            if query in item["value"].lower() or query in item["key"].lower():
                results.append(item)

        # sort by learning score (MOST IMPORTANT PART)
        results.sort(key=lambda x: x.get("score", 0), reverse=True)

        return results

    # ---------------- LEARNING FEEDBACK ----------------
    def feedback(self, user_input, response, rating=1):

        data = self._load()

        data.append({
            "key": "feedback",
            "value": {
                "input": user_input,
                "response": response,
                "rating": rating
            },
            "score": rating,
            "time": str(datetime.now())
        })

        self._save(data)

    # ---------------- GET BEST MEMORY ----------------
    def best_memories(self, limit=5):

        data = self._load()

        data.sort(key=lambda x: x.get("score", 0), reverse=True)

        return data[:limit]