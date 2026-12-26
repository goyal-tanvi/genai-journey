
def duplicate(nums, k):
    seen={}
    for i in range(len(nums)):
        n=nums[i]    #n=1
        if n in seen :
            if i-seen[n]<=k:   #3-0<=3 
                return True
        seen[n]=i           #seen[1]=0    seen[2]=1  seen[3]=2
    return False    

nums=[1,2,3,1]
k=3
print(duplicate(nums, k))

nums1=[1, 2, 3, 1, 2, 3]
k1=2
print(duplicate(nums1, k1)) 