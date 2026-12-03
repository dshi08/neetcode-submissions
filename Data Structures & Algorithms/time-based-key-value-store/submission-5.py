class TimeMap:
    def __init__(self):
        self.d = {}

    def set(self, key: str, value: str, timestamp: int) -> None:
        self.d.setdefault(key, []).append((timestamp, value))

    def get(self, key: str, timestamp: int) -> str:
        if key not in self.d:
            return ""
        values = self.d[key]
        i = 0
        j = len(values) - 1

        if len(values) == 1:
            return values[0][1] if timestamp >= values[0][0] else ""
        
        if values[0][0] > timestamp:
            return ""
    
        while i <= j:
            mid = i + (j-i) // 2
            if values[mid][0] == timestamp:
                return values[mid][1]
            elif values[mid][0] > timestamp:
                j = mid - 1
            elif values[mid][0] < timestamp:
                i = mid + 1
        return values[mid - 1][1] if values[mid][0] > timestamp else values[mid][1]
