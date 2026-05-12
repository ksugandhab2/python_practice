print("access nested dict")

person = {"name": "Carol", "address": {"city": "Paris", "zip": "75001"}}
city=person["address"]["city"]
print("City :",city)