def finding(x):
    result=""
    new=[]
    value=""
    for i in range(0,len(x),+1):
        if x[i] != " ":
            result=result+x[i]
        else:
            new.append(result)
            result=""
    new.append(result)        
    # print(new)
    for k in new:
        value= k+" "+value
    print(value)    
        
    
finding("jack of all trade")
finding("jack of the all trade")