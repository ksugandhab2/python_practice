print("add to list as key value in dict")
keys = ["name", "age", "city"] 
values = ["Bob", 25, "London"]

my_dict=dict(zip(keys,values))
print(my_dict)

print("2nd approach")
my_dict2={k:v for k,v in zip(keys,values)}
print(my_dict2)