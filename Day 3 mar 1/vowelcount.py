def finding(x):
    k = 4
    temp = ""
    output = ""
    # vowel="aeiouAEIOU"
    for i in range(0, len(x), k):
        if i % 2 != 0:
            temp = x[i : i + k]
        if i % 2 == 0:
            temp = x[i : i + k][::-1]
        output += temp + " "
    print(output)


finding("abcdefghijklmnop")
# output dcba efgh lkji mnop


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
