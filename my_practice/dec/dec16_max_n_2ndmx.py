mylist=[34,45,21,31, 78,67,42,89]
max_num=max(mylist)
print("max_num",max_num) 
min_num=0 #min(mylist)
for num in mylist:
    # print("num",num)
    if num < max_num and num > min_num:
        min_num=num
print("2nd max", min_num)


