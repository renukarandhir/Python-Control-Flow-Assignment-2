def process_prices(prices):

    discounted = list(map(lambda x: x * 0.90, prices))

    filtered = list(filter(lambda x: x > 300, discounted))

    return discounted, filtered


discounted_prices, filtered_prices = process_prices(
    [100, 500, 900, 50, 750]
)

print("Discounted Prices:", discounted_prices)
print("Filtered Prices:", filtered_prices)