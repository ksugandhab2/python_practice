def calc(n):
    if n > 0:
        calc(n-1)
        k = n ** 2
        print(k)
        calc(n-1)

calc(3)