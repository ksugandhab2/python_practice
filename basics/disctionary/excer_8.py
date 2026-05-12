keys = ["math", "science", "english", "history"] 
default = 0

my_dict=dict.fromkeys(keys, default) 
print(my_dict)

print("2nd approach")

my_dict2={k:default for k in keys}
print(my_dict2)