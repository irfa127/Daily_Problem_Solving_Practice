def finding_majority(x):
    count = {}
    max_count = 0
    max_el = 0
    for el in x:
        if el not in count:
            count[el] = 1
        else:
            count[el] += 1
        if count[el] > max_count:
            max_count = count[el]
            max_el = el

    print(max_el)


finding_majority([3, 3, 4, 5, 6, 3, 3, 3, 3])
