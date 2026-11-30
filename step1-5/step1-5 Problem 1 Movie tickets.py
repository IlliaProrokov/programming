
# Name:Illia Prorokov


CHILD_PRICE = 8.00
ADULT_PRICE = 12.50
SENIOR_PRICE = 9.00

#Problem 1: Movie tickets

def ticket_price(age):
    if age < 12:
        return CHILD_PRICE
    elif age >= 65:
        return SENIOR_PRICE
    else:
        return ADULT_PRICE

def main():
    print("=========================")
    print("   Medina Movie Night")
    print("=========================")

    tickets = int(input("How many tickets? "))
    total = 0.0

    for i in range(1, tickets + 1):
        age = int(input(f"Age of person {i}: "))
        price = ticket_price(age)
        print(f"  Ticket {i}: ${price:.2f}")
        total += price

    print(f"Total: ${total:.2f}")
    print("Thanks for coming to \"Movie Night\"!")


if __name__ == "__main__":
    main()

#Problem 2: Step counter

DAILY_GOAL = 8000
DAYS = 5



def met_goal(steps):
    return steps >= DAILY_GOAL



def main():
    total_steps = 0
    goal_days = 0

    for day in range(1, DAYS + 1):
        steps = int(input(f"Steps on day {day}: "))
        total_steps += steps
        if met_goal(steps):
            goal_days += 1

    average = total_steps / DAYS

    print(f"\nTotal steps:   {total_steps}")
    print(f"Average steps: {average:.1f}")
    print(f"Goal met on {goal_days} of {DAYS} days")

    if goal_days == DAYS:
        print("Perfect week!")


if __name__ == "__main__":
    main()






#Problem 3: Parking garage

BASE_HOURS = 2
BASE_FEE = 3.00
HOURLY_RATE = 1.50
MAX_FEE = 12.00


def parking_fee(hours):
    if hours <= BASE_HOURS:
        fee = BASE_FEE
    else:
        fee = BASE_FEE + (hours - BASE_HOURS) * HOURLY_RATE

    if fee > MAX_FEE:
        fee = MAX_FEE

    return fee



def main():
    cars = 0
    total_money = 0.0

    hours = float(input("Hours parked (0 to stop): "))
    while hours != 0:
        fee = parking_fee(hours)
        print(f"Fee: ${fee:.2f}")
        cars += 1
        total_money += fee
        hours = float(input("Hours parked (0 to stop): "))

    print(f"Cars: {cars}")
    print(f"Money collected: ${total_money:.2f}")


if __name__ == "__main__":
    main()





#Problem 4: Draw a box



MIN_SIZE = 2
MAX_SIZE = 20


def get_size(prompt):
    size = int(input(prompt))
    while size < MIN_SIZE or size > MAX_SIZE:
        print("Please enter 2 to 20.")
        size = int(input(prompt))
    return size

def draw_box(width, height):
    for _ in range(height):
        print("#" * width)


def main():
    width = get_size("Width (2-20): ")
    height = get_size("Height (2-20): ")

    draw_box(width, height)

    total_signs = width * height
    print(f"That box used {total_signs} \"#\" signs.")


if __name__ == "__main__":
    main()




#Problem 5: Unit converter menu


CM_PER_INCH = 2.54
KG_PER_POUND = 0.4536

def inches_to_cm(inches):
    return inches * CM_PER_INCH

def pounds_to_kg(pounds):
    return pounds * KG_PER_POUND

def print_menu():
    print("\n--- Unit Converter ---\n1. Inches to centimeters\n2. Pounds to kilograms\n3. Quit")

def main():
    choice = ""

    while choice != "3":
        print_menu()
        choice = input("Choice: ")

        if choice == "1":
            inches = float(input("Inches: "))
            cm = inches_to_cm(inches)
            print(f"{inches} in = {cm:.2f} cm")
        elif choice == "2":
            pounds = float(input("Pounds: "))
            kg = pounds_to_kg(pounds)
            print(f"{pounds} lb = {kg:.2f} kg")
        elif choice != "3":
            print("Please choose 1, 2, or 3.")

    print("Goodbye!")


if __name__ == "__main__":
    main()
