# Program: Problem 8 - Highest temperature

temps = [61, 58, 67, 72, 64, 59, 70]
highest = temps[0]

for temp in temps:
    if temp > highest:
        highest = temp

print("Highest:", highest)
