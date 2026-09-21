mylist=[34,45,21,31,78,67,42,89]
mylist=[10,20,30,40]
# print(len(mylist))
def unsorted(mylist):

    for i in range(len(mylist)-1):
        if mylist[i] < mylist[i+1]:
            temp=True
            return temp
    else:
        print("not sorted")

    

