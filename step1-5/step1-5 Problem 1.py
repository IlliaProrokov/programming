# Name: Illia Prorokov


#Problem 1: Movie tickets

CHILD_PRICE = 8.00
ADULT_PRICE = 12.50
SENIOR_PRICE = 9.00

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
