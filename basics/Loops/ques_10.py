list1 = [10, 20, 30, 40, 50]
# list1.reverse()
list2=[]

print(list1)
    # list2.append(i)


print("+++approach 2")

for i in range(len(list1)-1,-1,-1):
    # print(list1[i])
    list2.append(list1[i])

print(list2)
