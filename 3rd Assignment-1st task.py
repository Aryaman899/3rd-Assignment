
def factorial(n):

    if n == 0:
        return 1
    else:
        return n * factorial(n-1)

m=(input("Enter a number:"))
print(f"Factorial of {m} is:{factorial(int(m))}")