def finding(a, b):
    for i in range(0, len(a) - 1, +1):
        if len(a) == len(b) and a[i] == b[i]:
            x = False
        else:
            x = True
    print(x)
finding("abc", "ab")
finding("abc", "adc")
finding("abc", "abc")
