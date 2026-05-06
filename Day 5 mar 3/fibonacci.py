def finding(n):
    a = 0
    b = 1
    if n == 1:
        print(a)
        return
    if n == 2:
        print(b)
        return
    if n == 3:
        print(b)
        return
    for i in range(3, n + 1, +1):
        temp = a + b
        a = b
        b = temp
    print(b)
finding(1)
finding(4)
finding(6)
finding(8)
