
def book_shelf(book,index):
    for j in range(0,len(book)):
        for i in range(0,len(book)-1):
            if book[i] > book[i+1]:
                temp=book[i]
                book[i]=book[i+1]
                book[i+1]=temp
    for k in range(0,len(book)-1):  
        if book[k] < index and index < book[k+1]:
            book.insert(k+1,index)
            break
            print(book[k],k) 



        
book_shelf([98, 75, 60, 50, 40, 25], 55)
    