import math
from typing import List, Union

Number = Union[int, float]

class StatEngine:
    def __init__(self, data):
        if not data:
            raise ValueError("Dataset cannot be empty.")

        self.data = self._clean_data(data)

        if len(self.data) == 0:
            raise TypeError("No valid numeric data found.")

    def _clean_data(self, data):
        cleaned = []
        for item in data:
            if isinstance(item, (int, float)):
                cleaned.append(item)
            elif isinstance(item, str):
                try:
                    cleaned.append(float(item))
                except:
                    continue
        return cleaned

    # CENTRAL TENDENCY
    def get_mean(self) -> float:
        return sum(self.data) / len(self.data)

    def get_median(self) -> float:
        sorted_data = sorted(self.data)
        n = len(sorted_data)
        mid = n // 2

        if n % 2 == 0:
            return (sorted_data[mid - 1] + sorted_data[mid]) / 2
        return sorted_data[mid]

    def get_mode(self):
        freq = {}
        for num in self.data:
            freq[num] = freq.get(num, 0) + 1

        max_count = max(freq.values())

        if max_count == 1:
            return "No mode (all values unique)"

        return [k for k, v in freq.items() if v == max_count]

    # DISPERSION
    def get_variance(self, is_sample=True):
        n = len(self.data)
        mean = self.get_mean()

        if is_sample and n < 2:
            raise ValueError("Sample variance requires at least 2 data points.")

        divisor = (n - 1) if is_sample else n

        variance = sum((x - mean) ** 2 for x in self.data) / divisor
        return variance

    def get_standard_deviation(self, is_sample=True):
        return math.sqrt(self.get_variance(is_sample))

    # OUTLIERS
    def get_outliers(self, threshold=2):
        mean = self.get_mean()
        std = self.get_standard_deviation()

        if std == 0:
            return []

        return [x for x in self.data if abs(x - mean) > threshold * std]