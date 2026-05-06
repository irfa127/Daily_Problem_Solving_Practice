def finding_matrix(m, x):
    for i in range(0, len(m), +1):
        output = m[i]
        start = 0
        end = len(output) - 1

        while start <= end:
            middle = (start + end) // 2

            if output[middle] == x:
                print(i, middle)
                return
            if output[middle] < x:
                start = middle + 1
            else:
                end = end - 1


finding_matrix(
    [[15, 20, 40, 85], [20, 35, 80, 95], [30, 55, 95, 105], [40, 80, 100, 120]], 55
)
