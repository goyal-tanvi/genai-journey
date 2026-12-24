def longest_consecutive(nums):
    if(nums==[]):
        return 0
    s=sorted(set(nums))
    count=1
    best=1
    
    for i in range(1,len(s)):
        if s[i]== s[i-1]+1:
            count +=1
        else:
           count = 1
        best=max(best, count)   
            
    return best

nums= [100, 4, 200, 1, 3, 2]  #[1,2,3,4,100]
print(longest_consecutive(nums))

nums= []  
print(longest_consecutive(nums))

nums= [0, 3, 7, 2, 5, 8, 4, 6, 0, 1]   
print(longest_consecutive(nums))

nums1= [1, 2, 3, 10, 11]    
print(longest_consecutive(nums1))