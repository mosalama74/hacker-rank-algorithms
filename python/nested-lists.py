# problem https://www.hackerrank.com/challenges/nested-list/problem

students = []
for _ in range(int(input())):
    name = input()
    score = float(input())
    students.append([name, score])


def get_students_sorted_by_score(students):
    return sorted(students, key=lambda student: student[1])


students_score = get_students_sorted_by_score(students)
print(students_score)

min_score = students_score[0][1]
print(min_score)

last_index_with_mini_score = max(
    i for i, student in enumerate(students_score) if student[1] == min_score
)


student_with_second_lowest_score = []

for student in students_score:
    if student[1] == students_score[last_index_with_mini_score + 1][1]:
        student_with_second_lowest_score.append(student[0])

for student in sorted(student_with_second_lowest_score, reverse=False):
    print(student)
