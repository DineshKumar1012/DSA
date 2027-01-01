# Striver's 150 - Basic
# Problem: Find Missing Number
# Assumption: The array contains N-1 distinct numbers from 1 to N.
# Time Complexity: O(n)
# Space Complexity: O(1)

def find_missing_number(nums: list[int], n: int) -> int:
    expected_sum = n * (n + 1) // 2
    actual_sum = sum(nums)
    return expected_sum - actual_sum
