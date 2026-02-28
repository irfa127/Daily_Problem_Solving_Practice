def finding(string, sub):
    x = ""
    for i in range(0, len(string) - 1, +1):
        if len(string) == len(sub) and string[i] == sub[i]:
            x = "false"
        else:
            x = "True"
    print(x)
    print(string[i], sub[i])


finding("abc", "ab")
finding("abc", "adc")
finding("abc", "abc")
