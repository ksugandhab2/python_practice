num=765432
print("""Approach 1 with string""")
str_num=list(str("765432"))
new_list=[]
for i in range(len(str_num)-1,-1,-1):
    new_list.append((str_num[i]))
reverse_string="".join(new_list)
reverse_int=int(reverse_string)
print(reverse_int)

print("""Approach 2 with mathematical""")

reverse_num=0

while num !=0:
    digit = num % 10
    reverse_num=(reverse_num* 10)+digit
    num=num//10
print(reverse_num)



    


