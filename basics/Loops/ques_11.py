#oringinal_string=input("given string :")
oringinal_string="Python"
list1=list(oringinal_string)
print(list1)
new_list=[]
# reversed_str=""

for i in range(len(list1)-1,-1,-1):
    print(list1[i])
    new_list.append(list1[i])

print(new_list)
reverse_string="".join(new_list)
print(reverse_string)
# print(reversed_str)