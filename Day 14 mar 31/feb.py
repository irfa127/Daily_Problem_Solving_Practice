def feb(x):
    a = 0
    b = 1
    temp = 0
    if x <=1:
        temp = 0
        return
    if x <= 3:
        temp = 1
        return
    
    for i in range(3, x + 1, +1):   
        temp = b + a
        a = b
        b = temp

    print(b)



feb(8)
# feb(0)
# feb(1)
# feb(2)
# feb(3)
