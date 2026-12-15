# Day 02 - LeetCode #2469
# Problem: Convert the Temperature
# Difficulty: Easy
# Time Complexity: O(1)
# Space Complexity: O(1)

class Solution:
    def convertTemperature(self, celsius: float) -> list[float]:
        kelvin = celsius + 273.15
        fahrenheit = celsius * 1.80 + 32.00
        return [kelvin, fahrenheit]