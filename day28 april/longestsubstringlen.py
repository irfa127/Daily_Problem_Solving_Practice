

def longest_subArray(sub):
    new=[]
    for i in range(0,len(sub),+1):
        for j in range(i+1,len(sub)):
            if sub[i] > sub[j]:
                new.append(sub[:j])
    # print(new)
    for k in new:
        print(len(k))
        # print(k)
longest_subArray([1,3,5,4,7])