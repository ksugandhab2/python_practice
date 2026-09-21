mylist=[1,2,3,4,2,3,5,6]
mylist.sort()
print(mylist)
newlist=set(mylist)
print(newlist)
print(type(newlist))
mlist=[]
nlist=[]
for num in newlist:
    mlist.append(num)
print("mlist:", mlist)
print("====================="*2)
for num in mylist:
    if num not in nlist:
        nlist.append(num)
    else:
        pass
print("nlist:" ,nlist)