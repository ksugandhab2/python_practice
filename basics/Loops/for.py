print("each fruit in fruit list")

fruits =["apple","banana","cherry"]
for fruit in fruits:
    print(fruit)

print("print item 'banana' from list")

for x in 'banana':
    print(x)

print(" exist the list whne x is banana")

for x in fruits:
    print(x)
    if x == "banana":
        break
        
print("skip banana")

for x in fruits:
    
    if x == "banana":
        continue
    print(x)


print("++++++Range= function returns a sequence of numbers, starting from 0 by default, and increments by 1 (by default), and ends at a specified number.++++++")
print("here it will print from 0 to 5")
for x in range(6):##here it will take till 6 and default 0 and incrment 1
    
    print(x)
print("here it will print from 2 to 5")
for x in range(2,6):#here it will print from 2 to 5
    
    print(x)

print("here it will print from 2 to 29 and skip by increment 3 example 2 ,5,8")
for x in range(2,30,3):#here it will print from 2 to 29 and skip 3 steps
    
    print(x)
    
print("++++++++nested loop - Print each adjective for every fruit:")

adj =  ["red", "big", "tasty"]
fruits = ["apple", "banana", "cherry"]

for x in adj:
    for y in fruits:
        print(x,y)

print("+++++Write a program to display numbers from -10 to -1 using a for loop.++++++")

for x in range(-10,0):
    print(x)

print("===Write a program to display a message “Done” after the successful execution of a for loop that iterates from 0 to 4.======")
for x in range(5):
    print(x)
else:
    print("Done!")

