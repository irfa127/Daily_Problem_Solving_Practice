def finding(x, changing):
    temp = []
    empty = []
    final = ""
    for i in range(0, len(x) - changing, +1):
        temp.append(x[i])
    for j in range(len(x) - 1, changing, -1):
        empty.append(x[j])
        final = empty + temp
    print(final)


finding([1, 2, 3, 4, 5], 2)
finding("python",3)
