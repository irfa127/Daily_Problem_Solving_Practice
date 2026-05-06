def list(start, end):
    new = []
    for x in range(start, end):
        if x <= 1:
            continue

        flag = True
        for i in range(2, x):
            if x % i == 0:
                flag = False

        if flag == True:
            new.append(x)

    return new


print(list(10, 30))
