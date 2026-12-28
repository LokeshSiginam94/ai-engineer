# LeetCode 1672 - Richest Customer Wealth
# Difficulty: Easy
# Topic: Array, Matrix
# Time Complexity: O(m * n)
# Space Complexity: O(1)

from typing import List

class Solution:
    def maximumWealth(self, accounts: List[List[int]]) -> int:
        return max(map(sum, accounts))