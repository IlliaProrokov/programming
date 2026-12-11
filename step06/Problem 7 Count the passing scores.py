# Program: Problem 7 - Count the passing scores

scores = [88, 64, 92, 71, 55, 79, 100]
passing_count = 0

for score in scores:
    if score >= 70:
        passing_count += 1

print(f"{passing_count} of {len(scores)} scores are passing.")
