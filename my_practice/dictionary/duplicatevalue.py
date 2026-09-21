input={"a": 10, "b": 20, "c": 10, "d": 30, "e": 20}

s=set()
duplicate=set()
# print(s)


for value in input.values():  #[10,20,20]
    if value in s:
        duplicate.add(value)
    else:
        s.add(value)

print(duplicate,s)
