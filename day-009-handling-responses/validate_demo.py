
import json

def response_handle(text):
    try:
        data= json.loads(text)
    except json.JSONDecodeError:
        return  None , "not valid json format"

    if not isinstance(data.get("product"),str):
        return None,"product must be in text"
    
    price=data.get("price")

    if price is not None and not isinstance(price,(int,float)):
        return None ,"price must be in number"

    if price is not None and price < 0:
        return None,"price is negative"

    return data , None

text='{"product":"Zenbook","price":65000}'
print(response_handle(text))

text1='Hello I am fine how are you:{"product":"Zesbook","price":65000}'
print(response_handle(text1))

text2='{"product":"Zenbook","price":"str"}'
print(response_handle(text2))

text3='{"product":"Zenbook","price":-5}'
print(response_handle(text3))

