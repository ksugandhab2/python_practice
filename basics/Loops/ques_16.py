num=121
temp=num
reverse_num=0
while num !=0:
    digit = num % 10
    reverse_num=(reverse_num* 10)+digit
    num=num//10
if reverse_num == temp:
    print("yes")
else:
    print("no")