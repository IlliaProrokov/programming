#Problem 2: Ticket price
age = int(input("Age: "))

if age < 5:
    print("Free")
elif age < 12:
    print("Child ticket: $5")
else:
    print("Adult ticket: $10")