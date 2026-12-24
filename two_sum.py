def two_sum(nums,target):
    d={}
    for indx,val in enumerate(nums):
        diff = target - val
        if diff in d:
            return [d[diff],indx]
        d[val] = indx

nums = [3,4,5,6]
target = 7
print(two_sum(nums,target))