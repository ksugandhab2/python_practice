"""Logic operator and """
"""
True and False
True True - True
True False - False
False True - False
False False - False
expression only true when both the expression is true

or

True True - True
True False - True
False True - True
False False- False


expression only False when both the expression is False
"""


number=int(input("Type a number and I will tell you whether number is in between 1 to 10 :"))

if number > 1 and number < 10:
    print("number between 1 and 10")

print("=====================================")

if (True and True):
    print("number between 1 and 10")
else:
    print(False)
