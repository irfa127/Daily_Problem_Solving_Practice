def finding_Square(x):
    temp = " "
    for i in range(1, x + 1, +1):
        if i == 1 or i == x:
            print(temp)
            print("* " * x)
        else:
            print(temp)
            print("* " + "  " * (x - 2) + "*")
            


finding_Square(3)
