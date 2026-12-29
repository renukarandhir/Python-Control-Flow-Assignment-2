def factorial(n):
    if n < 0:
        print("Error: Negative number is not allowed")
        return

    if n == 0 or n == 1:
        return 1

    return n * factorial(n - 1)


print(factorial(5))
print(factorial(0))
factorial(-3)