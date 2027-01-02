# Striver's 45 - Day 1
# Problem: Maximum Subarray
# Algorithm: Kadane's Algorithm
# Time Complexity: O(n)
# Space Complexity: O(1)
# Given an integer array nums, find the subarray with the largest sum and return the sum of the elements present in that subarray.

# A subarray is a contiguous non-empty sequence of elements within an array.

# Example 1:
# Input: nums = [2, 3, 5, -2, 7, -4]

# Output: 15

# Explanation:

# The subarray from index 0 to index 4 has the largest sum = 15

# Example 2:
# Input: nums = [-2, -3, -7, -2, -10, -4]

# Output: -2

# Explanation:

# The element on index 0 or index 3 make up the largest sum when taken as a subarray

# Now Your Turn!

class Solution:
    def maxSubArray(self, nums: list[int]) -> int:
        current_sum = nums[0]
        max_sum = nums[0]

        for num in nums[1:]:
            current_sum = max(num, current_sum + num)
            max_sum = max(max_sum, current_sum)

        return max_sum
