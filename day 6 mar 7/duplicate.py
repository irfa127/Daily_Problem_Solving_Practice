def finding_duplicate(x):
    duplicate = []
    for el in x:
        if el not in duplicate:
            duplicate.append(el)
    print(duplicate)


finding_duplicate([1, 2, 2, 3, 4, 4, 5])
