
def reverse(x):
    result=''
    if type(x) == int:
        while x > 0:
            y=x%10
            result=result+str(y)
            x=x//10
        print(result)
    else:
        for i in range(0,len(x),+1):  
            result=x[i]+result
        print(result)    

    
reverse(12345)
reverse('hello')




