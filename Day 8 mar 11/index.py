
def finding_value(x):
    max_profit=0
    result=0
    new=[]
    max_result=0
    for i in range(0,len(x),+1):
        y=x[i]
        for j in range(i+1,len(x),+1):
            result=x[j]-x[i]
            if result > max_profit:
                max_profit=result
                new.append(max_profit)
                 
                
    for k in new:
        if k > max_result :
            max_result=k
    print(max_result)   
    # print(y)  
    
finding_value([7,1,5,3,6,4])    
    