nums = [-2,1,-3,4,-1,2,1,-5,4]

min_prefix = 0
prefix = 0
best = float('-inf')
for num in nums:
    prefix += num
    best = max(best, prefix - min_prefix)
    min_prefix = min(min_prefix, prefix)

print(best)


def maxSubArray(nums: list[int]) -> int:
    current_sum = max_sum = nums[0]
    
    for num in nums[1:]:
        current_sum = max(num, current_sum + num)
        max_sum = max(max_sum, current_sum)
    
    return max_sum