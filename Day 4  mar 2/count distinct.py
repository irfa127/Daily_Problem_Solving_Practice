# 1st approach


# def finding(x):
#     vowel = "aeiouAEIOU"
    
#     for i in range(0, len(x), +1):
#         count = 0
#         if x[i] in vowel:  
#             count +=1

#         # print(count)        
#         if count >=1:
#             print(count)
#             break
# finding("cool")
# finding("meeow")


# 2nd approach

def finding(x):
    x = set(x)
    count=0
    vowel = "aeiou"
    for el in x:
        if el in vowel:
            count=count+1
        print(count)  
        break  
            
finding("cool")         

