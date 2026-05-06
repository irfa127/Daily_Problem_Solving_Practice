def finding(x,k):
    output=[]
    for i in range(0,len(x)-1):
        if x[i] - x[i+1] ==k:
            output.append(0)
        else:
            output.append(1)  
    print(output)     
finding([50,65,85,98,35],15)
    
    
