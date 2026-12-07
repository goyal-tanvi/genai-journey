def two_sum(nums, target):
    seen = {}
    for i, n in enumerate(nums):
       if target - n in seen:.
       
            return [seen[target-n], i]
       seen[n] = i

nums = [2,7,9,11]
target = 20
print(two_sum(nums, target))