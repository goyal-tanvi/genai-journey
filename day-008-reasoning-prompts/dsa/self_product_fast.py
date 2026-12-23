def self_product_fast(nums):
    n=len(nums)
    result=[1]*n

    left=1
    for i in range(n):
        result[i]=left
        left=left*nums[i]

    right=1
    for i in range(n-1, -1, -1):    
        result[i]=result[i]*right
        right=right*nums[i]
    return result

nums=[1,2,3,4]
print(self_product_fast(nums))   #[24,12,8,6] 

nums1=[2,3,4]
print(self_product_fast(nums1))
