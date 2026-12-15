#1 Slicing Program
nums=[5, 10, 15, 20, 25,30]
print(nums[:3])
print(nums[-2:])
print(nums[1:])


#2 Average Program
def average(nums):
    
    if len(nums)!=0:
        return sum(nums)/len(nums)
    return 0


nums=[1,2,3,4,6,7]
num=[]
print(average(nums))
print(average(num))


#3 Word count
def count_word(words):
    counts={}
    for n in words:
        counts[n]=counts.get(n,0)+1
    return counts

words = ["ai", "ml", "ai", "dl", "ai"]
print(count_word(words))


#4 Comprehensive even numbers
def even_num(num):
    return [n for n in num if n%2==0]

nums=[2,4,5,1,8,10,13,22]
print(even_num(nums))    


#5 Comprehensive squre number
def square_num(num):
    return[n*n for n in num]


nums=[1,2,3,4,7,8]
print(square_num(nums))


