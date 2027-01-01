# Striver's 150 - Basic
# Problem: Remove Duplicates from Sorted Array
# Pattern: Two Pointers
# Time Complexity: O(n)
# Space Complexity: O(1)

class Solution:
    def removeDuplicates(self, nums: list[int]) -> int:
        if not nums:
            return 0

        unique_index = 0

        for index in range(1, len(nums)):
            if nums[index] != nums[unique_index]:
                unique_index += 1
                nums[unique_index] = nums[index]

        return unique_index + 1
