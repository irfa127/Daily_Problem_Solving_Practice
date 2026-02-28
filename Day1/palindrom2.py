def finding_palindrom(x):

    temp = x
    result = ""
    while x > 0:
        y = x % 10
        result = result + str(y)
        x = x // 10
    if int(result) == temp:
        print("palindrom")
    else:
        print("not a palindrom")


finding_palindrom(121)
finding_palindrom(123)
finding_palindrom(301)
# print(result, temp)
