# Illia Pororkov
# Program: Car Wash Fundraiser


# Prices and settings (named constants)
BASIC_PRICE = 8.00
DELUXE_PRICE = 12.00
ULTIMATE_PRICE = 18.00
TIRE_SHINE_PRICE = 3.00
MEMBER_DISCOUNT = 0.10
FUNDRAISING_GOAL = 250.00


# Write your functions here.


def main():
    """
    Purpose: Run the menu until the user ends the day.
    Parameters: none
    Returns: nothing
    """
    print("Car Wash Fundraiser")


if __name__ == "__main__":
    main()
# Contestant ID: 
# Program: Car Wash Fundraiser
# Description: Records car wash orders, tracks progress toward a $250 fundraising goal, and prints an end-of-day report.

# Prices and settings (named constants)
BASIC_PRICE = 8.00
DELUXE_PRICE = 12.00
ULTIMATE_PRICE = 18.00
TIRE_SHINE_PRICE = 3.00
MEMBER_DISCOUNT = 0.10
FUNDRAISING_GOAL = 250.00


def print_menu():
    """
    Purpose: Print a blank line followed by the main menu options.
    Parameters: none
    Returns: nothing
    """
    # Output
    print()
    print("===== CAR WASH FUNDRAISER =====")
    print("1. Wash a car")
    print("2. Show progress")
    print("3. End the day")


#SC1 get_whole_number
def get_whole_number(prompt, low, high):
    """
    Purpose: Prompt the user until they enter a whole number between low and high inclusive.
    Parameters: prompt (str), low (int), high (int)
    Returns: int - the validated whole number
    """
    # Input
    number = int(input(prompt))

    # Processing & Output (validation loop)
    while number < low or number > high:
        print(f"Please enter a whole number from {low} to {high}.")
        number = int(input(prompt))

    return number


def ask_yes_no(prompt):
    """
    Purpose: Prompt the user until they enter y, Y, n, or N.
    Parameters: prompt (str)
    Returns: bool - True for yes, False for no
    """
    # Input
    answer = input(prompt)

    # Processing & Output (validation loop)
    while answer != "y" and answer != "Y" and answer != "n" and answer != "N":
        print("Please type y or n.")
        answer = input(prompt)

    return answer == "y" or answer == "Y"


def package_name(choice):
    """
    Purpose: Return the name of the wash package for choices 1, 2, or 3.
    Parameters: choice (int)
    Returns: str - "Basic", "Deluxe", or "Ultimate"
    """
    # Processing
    if choice == 1:
        return "Basic"
    elif choice == 2:
        return "Deluxe"
    else:
        return "Ultimate"


def package_price(choice):
    """
    Purpose: Return the base price constant for package choices 1, 2, or 3.
    Parameters: choice (int)
    Returns: float - the price of the selected package
    """
    # Processing
    if choice == 1:
        return BASIC_PRICE
    elif choice == 2:
        return DELUXE_PRICE
    else:
        return ULTIMATE_PRICE


#SC2 calculate_car_total
def calculate_car_total(price, tire_shine, member):
    """
    Purpose: Calculate the total cost for one car with optional tire shine and member discount.
    Parameters: price (float), tire_shine (bool), member (bool)
    Returns: float - the final total for the car
    """
    # Processing
    total = price
    if tire_shine:
        total += TIRE_SHINE_PRICE
    if member:
        total = total * (1 - MEMBER_DISCOUNT)
    return total


def format_money(amount):
    """
    Purpose: Format a dollar amount with a dollar sign and two decimal places.
    Parameters: amount (float)
    Returns: str - formatted money string (e.g., "$15.00")
    """
    # Processing
    return f"${amount:.2f}"


#SC3 record_car
def record_car(car_number):
    """
    Purpose: Display packages, collect choices for one car, print its summary line, and return its total.
    Parameters: car_number (int)
    Returns: float - the total amount charged for this car
    """
    # Output (package options)
    print(f"1. Basic ({format_money(BASIC_PRICE)})")
    print(f"2. Deluxe ({format_money(DELUXE_PRICE)})")
    print(f"3. Ultimate ({format_money(ULTIMATE_PRICE)})")

    # Input
    choice = get_whole_number("Choose a package (1-3): ", 1, 3)
    tire_shine = ask_yes_no(f"Add tire shine for {format_money(TIRE_SHINE_PRICE)}? (y/n): ")
    member = ask_yes_no("Club member family? (y/n): ")

    # Processing
    name = package_name(choice)
    price = package_price(choice)
    total = calculate_car_total(price, tire_shine, member)

    description = name
    if tire_shine:
        description += ", tire shine"
    if member:
        description += ", member discount"

    # Output
    print(f"Car {car_number}: {description} -> {format_money(total)}")
    return total


#SC4 progress_bar
def progress_bar(total_raised):
    """
    Purpose: Build a 10-character progress bar representing progress toward FUNDRAISING_GOAL.
    Parameters: total_raised (float)
    Returns: str - progress bar formatted like "[##........]"
    """
    # Processing
    marks = int(total_raised / FUNDRAISING_GOAL * 10)
    if marks > 10:
        marks = 10

    bar = "["
    for i in range(10):
        if i < marks:
            bar += "#"
        else:
            bar += "."
    bar += "]"
    return bar


def show_progress(cars, total_raised):
    """
    Purpose: Print current fundraising progress statistics and progress bar.
    Parameters: cars (int), total_raised (float)
    Returns: nothing
    """
    # Processing & Output
    if cars == 0:
        print("No cars washed yet.")
    else:
        average = total_raised / cars
        percent = int(total_raised / FUNDRAISING_GOAL * 100)
        bar = progress_bar(total_raised)

        print("--- Progress ---")
        print(f"Cars washed:     {cars}")
        print(f"Total raised:    {format_money(total_raised)}")
        print(f"Average per car: {format_money(average)}")
        print(f"Goal:            {format_money(FUNDRAISING_GOAL)}")
        print(f"Progress:        {bar} {percent}%")


#SC5 end_day
def end_day(cars, total_raised, biggest_total, biggest_car):
    """
    Purpose: Print the end-of-day report summarizing cars washed, revenue, biggest order, and goal status.
    Parameters: cars (int), total_raised (float), biggest_total (float), biggest_car (int)
    Returns: nothing
    """
    # Output
    print("===== END OF DAY REPORT =====")

    # Processing & Output
    if cars == 0:
        print("No cars were washed today.")
    else:
        average = total_raised / cars
        print(f"Cars washed:     {cars}")
        print(f"Total raised:    {format_money(total_raised)}")
        print(f"Average per car: {format_money(average)}")
        print(f"Biggest car:     Car {biggest_car} ({format_money(biggest_total)})")
        print(f"Goal:            {format_money(FUNDRAISING_GOAL)}")

        if total_raised >= FUNDRAISING_GOAL:
            over_by = total_raised - FUNDRAISING_GOAL
            print(f"Goal reached! Over by {format_money(over_by)}.")
        else:
            needed = FUNDRAISING_GOAL - total_raised
            print(f"Still needed:    {format_money(needed)}")


def main():
    """
    Purpose: Run the menu until the user ends the day.
    Parameters: none
    Returns: nothing
    """
    # Input / Initial setup
    cars = 0
    total_raised = 0.0
    biggest_total = 0.0
    biggest_car = 0
    choice = 0

    # Processing & Output (main menu loop)
    while choice != 3:
        print_menu()
        choice = get_whole_number("Choose an option (1-3): ", 1, 3)

        if choice == 1:
            cars += 1
            car_total = record_car(cars)
            total_raised += car_total
            if car_total > biggest_total:
                biggest_total = car_total
                biggest_car = cars
        elif choice == 2:
            show_progress(cars, total_raised)
        elif choice == 3:
            end_day(cars, total_raised, biggest_total, biggest_car)

    print("Goodbye!")


if __name__ == "__main__":
    main()
