def duplicate(nums):
    count={}
    for n in nums:  #1
             count[n]= count.get(n, 0)+1
    return count


nums=[1,1,2,2,2,3,3,3,3,4,4,4,4,4]  #[1:1,2:2,3:3,4:4]
nums1=[]     #[]
print(duplicate(nums))
print(duplicate(nums1))