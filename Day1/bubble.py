def finding(bubble):
   
    swap=True


    while swap == True:
        swap = False
        for i in range(0,len(bubble)-1,+1):
            if bubble[i] > bubble[i+1]:
                temp=bubble[i]
                bubble[i]=bubble[i+1]
                bubble[i+1]=temp
                swap=True
    print(bubble)    
    # for i in range(len(bubble)):
    #     for y in range(len(bubble)-1):
    #         if bubble[y]>bubble[y+1]:
    #             temp=bubble[y]
    #             bubble[y]=bubble[y+1]
    #             bubble[y+1]=temp
    # print(bubble)

finding([50,90,40,10,20])    
finding([1000,2000,5000,8000,900,10,70])
finding([10,80,70,40,79,])



