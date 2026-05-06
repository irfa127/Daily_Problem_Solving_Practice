
def finding(x):
    result=[]
    for i in range(len(x)):
        max=x[i]
        index=x[i]
        for j in range(i+1,len(x)):
            if x[j] > max:
                max=x[j]
                break
        if index < max:
            result.append(max)
        else:
            result.append(-1)
    print(result)    
                
                
   
    
    
finding([4,5,2,10,8])                             