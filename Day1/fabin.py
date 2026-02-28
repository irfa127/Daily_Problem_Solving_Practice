def feb(n):
    a = 0
    b = 1

    if n == 0:
        print(a)
    elif n == 1:
        print(b)
    else:
        for i in range(3, n + 1):
            temp = a + b
            a = b
            b = temp
        print(b)


feb(8)
feb(1)
feb(0)
feb(2)
