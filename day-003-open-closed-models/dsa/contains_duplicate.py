def duplicate(nums):
    seen= set()
    for n in nums:
     if n in seen:
      return True
     seen.add(n)
    return False

#run
nums= [1,2,3,4]
nums2=[1,2,3,1]
print(duplicate(nums))
print(duplicate(nums2))