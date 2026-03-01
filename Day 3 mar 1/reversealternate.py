def finding(reverse):
    k = 3
    x = ""
    y = ""
    output = ""
    # print(x)
    for i in range(0, len(reverse), 3):
        if i % 2 != 0:
            x = reverse[i : i + 3]
        if i % 2 == 0:
            x = reverse[i : i + 3][::-1]
        output += x
    print(output)


finding("abcdefghijkl")
# output = cba def ihg jkl
