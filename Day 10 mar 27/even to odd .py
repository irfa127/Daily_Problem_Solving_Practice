def even_to_odd(x):
    new = []
    for i in range(0, len(x)):
        if x[i] % 2 == 0:
            new.append(x[i])
    for j in range(len(x)):
        if x[j] % 2 != 0:
            new.append(x[j])
    print(new)


even_to_odd([3, 1, 2, 4])
even_to_odd([1, 2, 3, 4, 6, 8, 9, 12])
# output[4, 2, 1, 3]
# output [2,4,6,8,12,1,3,9]
