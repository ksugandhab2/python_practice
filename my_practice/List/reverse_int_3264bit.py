def reverse_int(x: int) -> int:

    reversed_num = 0

    sign = -1 if x < 0 else 1
    x = abs(x)

    INT_MAX = 2**31 - 1

    while x > 0:

        digit = x % 10
        x = x // 10

        if reversed_num > (INT_MAX - digit) // 10:
            return 0

        reversed_num = (reversed_num * 10) + digit

    return sign * reversed_num


if __name__ == "__main__":

    reverse_num = reverse_int(120)

    print(reverse_num)



