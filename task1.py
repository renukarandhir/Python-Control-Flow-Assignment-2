order_amount = input("Enter order amount: ")

if order_amount.isdigit():

    order_amount = int(order_amount)

    if order_amount >= 2000:
        discount = 15

    elif order_amount >= 1500:
        discount = 10

    elif order_amount > 1000:
        discount = 7

    else:
        discount = 0

    discount_amount = order_amount * discount / 100

    subtotal = order_amount - discount_amount

    tax = subtotal * 5 / 100

    final_amount = subtotal + tax

    print("Order Amount:", order_amount)
    print("Discount:", discount, "%")
    print("Discount Amount:", discount_amount)
    print("Subtotal:", subtotal)
    print("Tax:", tax)
    print("Final Amount:", final_amount)

else:
    print("Error: Please enter a valid integer.")