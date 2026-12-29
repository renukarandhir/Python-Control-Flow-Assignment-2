orders = [1200, 2500, 800, 1750, 3000]

total_revenue = 0
discount_count = 0

print("Order Amount | Discount | Final Amount")

for order in orders:

    if order >= 2000:
        discount = 15

    elif order >= 1500:
        discount = 10

    elif order > 1000:
        discount = 7

    else:
        discount = 0

    discount_amount = order * discount / 100

    final_amount = order - discount_amount

    total_revenue = total_revenue + final_amount

    if discount > 0:
        discount_count = discount_count + 1

    print(order, "|", discount, "% |", final_amount)

print("Total Revenue:", total_revenue)
print("Discounted Orders:", discount_count)