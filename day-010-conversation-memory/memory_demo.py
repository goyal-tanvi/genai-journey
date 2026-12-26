history=[{"role":"system","content": "You are a helpful assistant."}]


def add(role,text):
    history.append({"role":role,"content":text})
 
add("user", "My name is Tanvi.")
add("assistant", "Nice to meet you, Tanvi.")
add("user", "What is my name?")
add("assistant", "Tanvi.")
add("user", "Thanks.")

def trim(history,n):
    return [history[0]]+history[1:][-n:]


print(len(history))
print(len(trim(history,2)))
print(trim(history ,2))
#print(history[2:])
