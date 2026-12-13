#1. Counter program
class Counter:
    def __init__(self):
        self.count=0


    def increment(self):   
        self.count +=1


c = Counter()
c.increment()
c.increment()
c.increment()
print(c.count)

#a=Counter()
#b=Counter()
#a.increment()
#a.increment()
#b.increment()
#print(a.count+b.count)


#2. Exception program

def safe_int(text):
    try:
        return int(text)
    except ValueError:
        return -1

print(safe_int(42))
print(safe_int("Hello"))
print(safe_int("^&*"))
print(safe_int(-2))


#3. File read and write

with open("hello.txt","w") as f:
    f.write("Hello GenAI")
with open("hello.txt","r") as f:
   print(f.read())



#4. File Write nd read

with open("Calculate.txt","w") as f:
    f.write("add/subtract/divide/multiply")
with open("Calculate.txt","r")  as f:
    print(f.read())  







