def finding(avg1, avg2):
    avg1_sum = 0
    avg2_sum = 0
    for i in range(0, len(avg1)):
        avg1_sum = avg1_sum + avg1[i]
    # print(avg1_sum)
    for j in range(0, len(avg2)):
        avg2_sum = avg2_sum + avg2[j]
    # print(avg2_sum)
    avg = avg1_sum / len(avg1)
    avg_two = avg2_sum / len(avg2)
    if avg < avg_two:
        print(avg2)
    if avg > avg_two:
        print(avg1)
    if avg == avg_two:
        print("both or equal")


finding([4, 1, 2, 3, 5], [1, 0, 0, 1, 2, 1, 0, 2])
finding([5, 5, 5, 5],[2, 3, 4, 6, 10] )
