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

        if not values or timestamp < values[0][0]:
            return ""
    
        while i <= j:
            mid = i + (j-i) // 2
            if values[mid][0] == timestamp:
                return values[mid][1]
            elif values[mid][0] > timestamp:
                j = mid - 1
            elif values[mid][0] < timestamp:
                i = mid + 1
        return values[i][1] if values[j][0] > timestamp else values[j][1]
