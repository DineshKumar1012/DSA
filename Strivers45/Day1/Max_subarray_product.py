# Given an integer array nums, return the maximum product of a non-empty contiguous subarray. A contiguous subarray contains consecutive elements from the original array. Return 0 when nums is empty.

# Example 1
# Input: nums = [2, 3, -2, 4]

# Output: 6

# Explanation: The subarray [2, 3] has product 2 × 3 = 6, which is the maximum product

# Example 2
# Input: nums = [-2, 0, -1]

# Output: 0

# Explanation: The subarray [0] gives product 0. The product of [-2, 0, -1] is 0, and no subarray gives a product greater than 0. The two negative values cannot be joined directly because the zero between them must remain part of any subarray containing both.

class Solution:
    def maxProduct(self, nums: list[int]) -> int:
        hi=lo=best = nums[0]
        for num in nums[1:]:
            prod = (num,hi*num,lo*num)
            hi,lo = max(prod),min(prod)
            best = max(best,hi)
        return best
