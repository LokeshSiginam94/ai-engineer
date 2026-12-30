# LeetCode 27: Remove Element
# Difficulty: Easy
# Approach: Two Pointers
# Time Complexity: O(n)
# Space Complexity: O(1)

class Solution:
    def removeElement(self, nums: list[int], val: int) -> int:
        k = 0

        for num in nums:
            if num != val:
                nums[k] = num
                k += 1

        return k


if __name__ == "__main__":
    nums = [3, 2, 2, 3]
    val = 3

    k = Solution().removeElement(nums, val)

    print("Output:", k)
    print("Array:", nums[:k])