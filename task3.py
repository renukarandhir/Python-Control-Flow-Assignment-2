orders = []

while True:

    print("\n1. Add Order")
    print("2. Show Orders and Totals")
    print("q. Quit")

    choice = input("Enter your choice: ")

    if choice == "1":

        amount = input("Enter order amount: ")

        if amount.isdigit():

            amount = int(amount)

            orders.append(amount)

            print("Order added successfully.")

        else:
            print("Invalid order amount.")
            continue

    elif choice == "2":

        total = 0

        for order in orders:

            if order >= 2000:
                discount = 15

            elif order >= 1500:
                discount = 10

            elif order > 1000:
                discount = 7

            else:
                discount = 0

            final_amount = order - (order * discount / 100)

            total = total + final_amount

            print("Order:", order)
            print("Discount:", discount, "%")
            print("Final Amount:", final_amount)

        print("Total Revenue:", total)

    elif choice == "q":

        print("Program ended.")
        break

    else:

        print("Invalid choice. Try again.")
        continue