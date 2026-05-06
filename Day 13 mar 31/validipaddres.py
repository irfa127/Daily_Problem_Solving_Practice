def finding_value(x):
    res = ""
    # response = []
    flag = True
    response=""
    # for i in range(0, len(x), +1):
    #     if x[i] != ".":
    #         res = res + x[i]
    #     else: 
    #         response.append(int(res))  
    #         res='' 

    #     # else:
    #     #     try:
    #     #         response.append(int(res))
    #     #     except:
    #     #         print(flag)
    #     #         return

    # response.append(int(res))
    # print(response)
    response = x.split(".")
    print(response)
    for k in response:
       if " " in k:
           flag = False
           break
       if int(k) >= 0 and int(k) <=255:
           flag=True
       else:
           flag = False
           break 
             
    print(flag)


finding_value("192.168.1.1")
finding_value("256.100.100.100")
finding_value("192.168.-1.1")
finding_value("192.168.   1.1")
