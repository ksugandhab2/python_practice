d1 = {"id": 1, "name": "John", "age": 30}
d2 = {"id": 1, "name": "John", "age": 31, "city": "Bangalore"}

common_keys=d1.keys() & d2.keys()
print("common_keys:",common_keys)
print("==========")

only_in_d1= d1.keys()-d2.keys()
print("only_in_d1:",only_in_d1)
print("==========")

only_in_d2=d2.keys()-d1.keys()
print("only_in_d2:",only_in_d2)

print("==========")

difference={}

for key in d1:  # noqa: PLC0206
    if key in d2 and d1[key] != d2[key]:
        difference[key]={
            "d1":d1[key],
            "d2":d2[key]
        }
print("difference:",difference)

same_value={}
for key in d1:  # noqa: PLC0206
    if key in d2 and d1[key] == d2[key]:
        same_value[key]=d1[key]

print("same value:",same_value)