
def finding(sub):
    for i in range(0,len(sub)):
        for j in range(i,len(sub)):
            x=sub[i:j+1]
            print(x)
finding("abcabcbb")
finding([1,2,3,1,2,3,1,2,3])        