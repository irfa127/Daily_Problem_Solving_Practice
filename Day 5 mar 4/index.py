def finding(el, x):
    output = []
    
    for i in range(len(el) - 1):
        if el[i+1] - el[i] == x:
            output.append(1)
        else:
            output.append(0)
            
    print(output)

finding([50, 65, 85, 98, 35], 15)
