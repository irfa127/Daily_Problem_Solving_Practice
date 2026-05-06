def finding(reverse):
    k = 3
    x = ""
    output = ""
    # print(x)
    for i in range(0, len(reverse), k):
        if i % 2 != 0:
            x = reverse[i : i + k]
        if i % 2 == 0:
            x = reverse[i : i + k][::-1]
        output += x
    print(output)
finding("abcdefghijkl")
finding("Irfana")
# output = cba def ihg jkl frI ana
