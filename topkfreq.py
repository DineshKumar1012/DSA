from collections import Counter
def top_k(nums,k):
    int_count = Counter(nums)
    most_common = int_count.most_common(k)
    return [num for num,count in most_common]

nums = [1,2,2,3,3,3]
k = 2
print(top_k(nums,k))