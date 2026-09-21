s="aabbcddee"
data={}

for char in s:
    if char in data:
        data[char]+=1
    else:
        data[char]=1
print(data)


for char in s:
    if data[char]==1:
        print(char)
        break
