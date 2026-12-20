n = int(input())
students_dict = {}

for _ in range(n):
    data = input().split()
    student, grade = data
    grade = int(grade)

    if student not in students_dict:
        students_dict[student] = []

    students_dict[student].append(grade)

for key, value in students_dict.items():
    average = sum(value) / len(value)
    print(f"{key} -> {' '.join(map(str, value))} ({average})")