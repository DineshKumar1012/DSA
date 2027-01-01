# Striver's 150 - Basic
# Problem: Move Zeroes to End
# Pattern: Two Pointers
# Time Complexity: O(n)
# Space Complexity: O(1)

class Solution:
    def moveZeroes(self, nums: list[int]) -> None:
        non_zero_index = 0

        for index in range(len(nums)):
            if nums[index] != 0:
                nums[non_zero_index], nums[index] = nums[index], nums[non_zero_index]
                non_zero_index += 1
