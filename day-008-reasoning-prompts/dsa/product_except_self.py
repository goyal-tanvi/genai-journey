def self_product(nums):
    result=[]
    for i in range(len(nums)):
        running=1
        for j in range(len(nums)):
            if j != i:
                running*=nums[j] 
        result.append(running)
    return result
            
nums=[1,2,3,4]
print(self_product(nums))   #[24,12,8,6]    