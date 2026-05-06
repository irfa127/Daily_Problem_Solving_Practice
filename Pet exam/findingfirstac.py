def finding(new, value):
    index = -1
    for i in range(0, len(new), +1):
        if value == new[i]:
            index = i
            break
    print(index)


finding([9, 7, 4, 1, 7, 0], 7)
