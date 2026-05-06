def finding_discount(x):
    if x > 1000:
        print(x-(x*10/100))
    elif x >= 500 and x<=1000:
        print(x-(x*5/100))
    else:
        print("no discount")
finding_discount(1200)            
finding_discount(200)  
finding_discount(700)  

