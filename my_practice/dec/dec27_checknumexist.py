def check_num(A,key):
    i = 0
    while i < len(A):
        if A[i] == key:
            return i
        i = i + 1
    return -1

A=[63,24,56,67,23,89]
findnum = check_num(A, 56)
print(findnum)