
def finding(binary,key):
    start=0
    end=len(binary)-1
    # middle=len(binary) //2
    

    while start <= end:
        middle=(start+end) //2
        if binary[middle] == key:
            print(True)
            break
        if binary[middle] < key:
            start=middle+1
            
        else:
            end=end-1
finding([10,20,30,40,80,90],90)
