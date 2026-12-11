# Program: Problem 9 - Lowest and which day

temps = [61, 58, 67, 72, 64, 59, 70]
lowest_index = 0

for i in range(len(temps)):
    if temps[i] < temps[lowest_index]:
        lowest_index = i

print(f"Lowest: {temps[lowest_index]} on day {lowest_index + 1}")
