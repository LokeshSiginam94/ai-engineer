# LeetCode 1480 - Running Sum of 1D Array
# Difficulty: Easy
# Time Complexity: O(n)
# Auxiliary Space Complexity: O(1), excluding output

class Solution:
    def runningSum(self, nums: list[int]) -> list[int]:
        total = 0
        L = []

        for i in nums:
            total += i
            L.append(total)

        return L