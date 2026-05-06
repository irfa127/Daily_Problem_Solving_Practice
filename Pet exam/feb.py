def finding_feb(x):
    a = 1
    b = 0
    new=[]
    if x == 1:
        print(1)
    if x == 0:
        print(0)
    if x == 2:
        print(1)
    for i in range(2, x + 1, 1):
        temp = a + b
        a = b
        b = temp
        new.append(b)
    print(new)
finding_feb(7)
