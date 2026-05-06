def replace_odd_zero(replace_odd_zero):
    for i in range(0, len(replace_odd_zero)):
        if i % 2 != 0:
            replace_odd_zero[i] = 0
    print(replace_odd_zero)


replace_odd_zero([4, 1, 2, 3, 5])
