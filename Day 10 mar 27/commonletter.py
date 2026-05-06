
 
def common(x):
    if len(x) == 0:
        return "invalid"
    elif len(x) == 1:
        return list(x[0])
    else:
        res = []
        word = x[0]

        for char in word:
            found_in_all = True

            for i in range(1, len(x)):
                if char not in x[i]:
                    found_in_all = False
                    break

            if found_in_all:
                res.append(char)

        return res


print(common(["label", "bella", "roller"]))
print(common(["label"]))                
print(common(["bAc", "Abc","cbA"]))