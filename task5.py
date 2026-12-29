daily = [200, 150, 0, 400, 50, -1, 3001]

total_sales = 0

for sale in daily:

    if sale == -1:

        print("Corrupted data found.")
        break

    elif sale == 0:

        print("No sales today.")
        continue

    elif sale > 0:

        total_sales = total_sales + sale

        print("Running Total:", total_sales)

print("Final Total:", total_sales)