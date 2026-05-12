print("++++++Write a program that accepts a number from the user and calculates the sum of all numbers from 1 up to that number.++++++")

def user_input():
    
    user_ip=int(input("please input "))
    x = 0
    for i in range(1,user_ip + 1):
        x += i
    print("sum is:", x)

    

if __name__ == "__main__":
    user_input()

print("++++Print multiplication table of a given number++++++")
n = 2
for i in range(1,11):
    product = n * i
    print("multiplication of 2 : ", product)