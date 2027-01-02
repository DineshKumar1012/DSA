# Given an integer array nums of size n. Return all elements which appear more than n/3 times in the array. The output can be returned in any order.

# Example 1:
# Input: nums = [1, 2, 1, 1, 3, 2]

# Output: [1]

# Explanation:

# Here, n / 3 = 6 / 3 = 2.

# Therefore the elements appearing 3 or more times is : [1]

# Example 2:
# Input: nums = [1, 2, 1, 1, 3, 2, 2]

# Output: [1, 2]

# Explanation:

# Here, n / 3 = 7 / 3 = 2.

# Therefore the elements appearing 3 or more times is : [1, 2]

class Solution:
    def majorityElementTwo(self, nums):
        candidate1 = None
        candidate2 = None
        count1 =0
        count2 =0 
        for num in nums:
            if num == candidate1:
                count1+=1
            elif num == candidate2:
                count2+=1

            elif count1 ==0:
                candidate1 = num
                count1=1

            elif count2 == 0:
                candidate2 = num
                count2=1

            else:
                count1-=1
                count2-=1

        res=[]
        for candidate in (candidate1,candidate2):
            if candidate is not None and nums.count(candidate) > len(nums)//3:
                if candidate not in res:
                    res.append(candidate)
        return res

            
        
