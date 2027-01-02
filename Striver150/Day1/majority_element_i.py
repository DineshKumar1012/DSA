# Striver's DSA - Day 1
# Problem: Majority Element I
# Algorithm: Boyer-Moore Voting Algorithm
# Assumption: A majority element is guaranteed to exist.
# Time Complexity: O(n)
# Space Complexity: O(1)

class Solution:
    def majorityElement(self, nums: list[int]) -> int:
        candidate = None
        count = 0

        for num in nums:
            if count == 0:
                candidate = num

            if num == candidate:
                count += 1
            else:
                count -= 1

        return candidate
