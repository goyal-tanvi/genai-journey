def top_k_frequent(nums,k):
    count={}
    for n in nums:
        count[n]=count.get(n,0)+1
        ordered=sorted(count, key=count.get, reverse=True)
    return ordered[:k]



print (top_k_frequent([1,2,2,2,3,3,3,3,3,7,7], 2)) 
print (top_k_frequent([2,4,4,4,4,5,5], 1))  
  
