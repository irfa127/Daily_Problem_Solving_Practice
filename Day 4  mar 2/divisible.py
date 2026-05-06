def function(x):
    result = []
    for i in range(0, len(x) - 1):
        if x[i + 1] % x[i] == 0:
            result.append(x[i + 1])
    print(result)
function([1, 2, 3, 6, 7])
