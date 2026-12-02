nums = [-2,1,-3,4,-1,2,1,-5,4]

min_prefix = 0
prefix = 0
best = float('-inf')
for num in nums:
    prefix += num
    best = max(best, prefix - min_prefix)
    min_prefix = min(min_prefix, prefix)

print(best)