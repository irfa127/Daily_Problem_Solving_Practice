def finding(x):
    count = {}
    for el in x:
        if el in count:
            count[el] += 1
        else:
            count[el] = 1
    for key in count:
        if count[key] ==1:
            print(key)       
finding("mississipie")


