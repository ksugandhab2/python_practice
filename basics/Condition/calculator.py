"""CALCULATOR"""

menuOption=input("+ - ADD  2 - SUBTRACT * - MULTIPLY / - DIVIDE: ")
firstNumber=int(input("first number: "))
secondNumber=int(input("second number: "))

if (menuOption == "+" ):
    print(firstNumber + secondNumber)
elif (menuOption == "-"):
    print(firstNumber - secondNumber)
elif (menuOption == "*"):
    print(firstNumber * secondNumber)
elif (menuOption == "/"):
    print(firstNumber / secondNumber)
else:
    print("output is unexpected")
    