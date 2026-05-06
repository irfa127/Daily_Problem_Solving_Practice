def finding(x):
    new = []
    count = 1

    for i in range(1, len(x)):
        if x[i] == x[i-1]:
            count += 1
        else:
            new.append(x[i-1])
            new.append(count)
            count = 1

    new.append(x[-1])
    new.append(count)

    print(new)

finding("aabcccccaaa")