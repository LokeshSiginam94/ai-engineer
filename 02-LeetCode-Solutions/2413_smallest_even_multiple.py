# LeetCode 2413: Smallest Even Multiple
# Difficulty: Easy
# Time Complexity: O(1)
# Space Complexity: O(1)

class Solution:
    def smallestEvenMultiple(self, n: int) -> int:
        if n % 2 == 0:
            return n
        else:
            return n * 2