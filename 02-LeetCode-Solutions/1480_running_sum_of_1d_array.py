# LeetCode 1480: Running Sum of 1D Array
# Difficulty: Easy
# Time Complexity: O(n)
# Space Complexity: O(n)

class Solution:
    def runningSum(self, nums: list[int]) -> list[int]:
        total = 0
        result = []

        for i in nums:
            total += i
            result.append(total)

        return result