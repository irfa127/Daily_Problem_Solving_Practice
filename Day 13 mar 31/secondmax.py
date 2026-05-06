def second_max(x):
    max=x[0]
    second=x[0]
    for i in range(len(x)):
        if x[i] > max:
            second=max
            max=x[i]
    for j in range(len(x)):
        if x[j] > second and x[j] < max:
            second=x[j]
    print(second)                




second_max([10, 99, 20, 4, 45, 22])
second_max([-10, -99, -20, -4, -45, -22])
