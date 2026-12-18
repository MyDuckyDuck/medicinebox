# === Stage 21: Скользящее среднее ===
# Project: MedicineBox
import statistics

class MovingAverage:
    def __init__(self, window):
        if window <= 0:
            raise ValueError("окно должно быть положительным")
        self.window = window
        self.values = []

    def add(self, value):
        self.values.append(value)
        if len(self.values) > self.window:
            del self.values[0]

    def average(self):
        if not self.values:
            return None
        return statistics.mean(self.values)

    def __len__(self):
        return len(self.values)

def rolling(values, window):
    result = []
    for i in range(len(values)):
        start = max(0, i - window + 1)
        result.append(statistics.mean(values[start:i + 1]))
    return result

def trailing(values, window):
    result = []
    for i in range(len(values)):
        start = max(0, i - window + 1)
        slice_values = values[start:i + 1]
        if len(slice_values) < window:
            result.append(None)
        else:
            result.append(statistics.mean(slice_values))
    return result
