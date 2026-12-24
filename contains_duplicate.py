def Contains_duplicate(nums):
    if len(set(nums)) == len(nums):
        return False
    else:
        return True

nums = [1,2,3,3]
print(Contains_duplicate(nums))