def sum_rec(n):
    """sum of n number"""
    if n==0:
        return 0
    return sum_rec(n-1)+n
num= input('Enter number:')
n=int(num)
print(sum_rec(n))
