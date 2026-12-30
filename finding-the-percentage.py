# https://www.hackerrank.com/challenges/finding-the-percentage/problem

n = int(input())
students_marks = {}
for _ in range(n):
    name, *line = input().split()
    std_scores = list(map(float, line))
    students_marks[name] = std_scores

query_name = input()


def get_std_avg_marks(std_name):
    std_marks = students_marks[std_name]
    return sum(std_marks) / len(std_marks)


print(f"{query_name} avg marks = {get_std_avg_marks(query_name):.2f}")
