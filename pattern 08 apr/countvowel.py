
# Input: "programming"
# Output: 3
def count_vowel(x):
    max=0
    count=0
    result="aeiou"
    for i in range(0,len(x),+1):
        if x[i] in result:
            count=count+1
    print(count)        
            
count_vowel("programming")             


        
        
