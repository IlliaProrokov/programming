# Program: Problem 12 - Average with a function


def average(numbers):
    total = 0
    for num in numbers:
        total += num
    return total / len(numbers)

quizzes = [8, 9, 7, 10]
tests = [80, 85, 90]

print("Quiz average:", average(quizzes))
print("Test average:", average(tests))
