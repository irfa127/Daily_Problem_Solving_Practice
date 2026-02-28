def finding(x):
    x = list(x)
    # for i in range(len(x)):
    #     for j in range(i+1,len(x)):
    #         if x[i] > x[j]:
    #             x[i],x[j] = x[j],x[i]
    # print(x)

    for i in range(0, len(x)):
        result=0
        for j in range(0, len(x)-1):
            if x[j] < x[j + 1]:
                temp = x[j]
                x[j] = x[j + 1] 
                x[j + 1]  = temp
    for k in range(len(x)-1,-1,-1):
        power=len(x)-i-1
        result=result+int(x[i])*10**power
        print( result)  



finding("1234")
# finding("10200")
# finding("5")
