history=[{"role":"system", "content":"you are a helpful assistant."}]

def add(role,text):
    history.append({"role":role,"content":text})

add("user","My name is Tanvi.")
add("assistant","Nice to meet you, Tanvi.")
add("user","what is my name?")


print(len(history))
#print(history)
print(history[-3:])
