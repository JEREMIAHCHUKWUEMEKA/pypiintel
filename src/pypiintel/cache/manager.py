import json
from pathlib import Path
from datetime import datetime, timedelta


class CacheManager:
    def __init__(self, cache_dir=".cache", ttl_hours=24):
        self.cache_dir = Path(cache_dir)
        self.cache_dir.mkdir(exist_ok=True)

        self.ttl = timedelta(hours=ttl_hours)

    def _cache_file(self, key: str):
        return self.cache_dir / f"{key}.json"

    def get(self, key: str):
        cache_file = self._cache_file(key)

        if not cache_file.exists():
            return None

        with open(cache_file, "r", encoding="utf-8") as f:
            cached = json.load(f)

        timestamp = datetime.fromisoformat(
            cached["timestamp"]
        )

        if datetime.utcnow() - timestamp > self.ttl:
            return None

        return cached["data"]

    def set(self, key: str, data: dict):
        cache_file = self._cache_file(key)

        payload = {
            "timestamp": datetime.utcnow().isoformat(),
            "data": data
        }

        with open(cache_file, "w", encoding="utf-8") as f:
            json.dump(payload, f, indent=2)

            