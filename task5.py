prices = [100, 250, 400, 1200, 50, 2000, 850]

expensive = list(filter(lambda x: x > 500, prices))

normal = list(filter(lambda x: x <= 500, prices))

print("Prices Above 500:", expensive)
print("Prices 500 or Below:", normal)