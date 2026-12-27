from bisect import bisect_right

class TimeMap:
    def __init__(self):
        self.store = {}   # key -> (times, values)

    def set(self, key: str, value: str, timestamp: int) -> None:
        entry = self.store.get(key)
        if entry is None:
            self.store[key] = ([timestamp], [value])
        else:
            entry[0].append(timestamp)
            entry[1].append(value)

    def get(self, key: str, timestamp: int) -> str:
        entry = self.store.get(key)
        if entry is None:
            return ""
        times, values = entry
        i = bisect_right(times, timestamp) - 1
        return values[i] if i >= 0 else ""