def highestMark(students):
    max_value = 0
    for i in range(0, len(students), +1):
        value = students[i]["marks"]
        if value > max_value:
            max_value = value
    print(max_value)


highestMark(
    students=[
        {"name": "A", "marks": 40},
        {"name": "B", "marks": 70},
        {"name": "C", "marks": 60},
    ]
)
