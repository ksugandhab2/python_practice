print("Count occurrences of a specific element in a list")

list1 = [10, 20, 10, 30, 10, 40, 50]
target = 10

x=list1.count(target)

print(f"{target} appears {x} times")

print("++++print odd position")

my_list = [10, 20, 30, 40, 50, 60, 70, 80, 90, 100]

for i in range(1,len(my_list),2):
    print(my_list[i])

