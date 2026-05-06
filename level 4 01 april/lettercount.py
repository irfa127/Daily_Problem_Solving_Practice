
def letter_count(x,word):
    res="" 
    new=[]
    count=0
   
    for i in range(0,len(x),+1):
        if x[i] != " ":
            res=res+x[i]
        else:
            new.append(res)
            res=""
    new.append(res)
    for k in new:
        if k == word:
            count=count+1  
    print(count)

letter_count('hello this a very nice good place very  nice ','nice')                      
