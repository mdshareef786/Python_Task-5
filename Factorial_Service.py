# Task 4: Factorial Service (Recursion)
# Create:
# def factorial(n):
# Handle:
# n = 0
# negative numbers (show error)


def factorial(n):
    # Handle negative numbers
    if n < 0:
        return "Error: Factorial is not defined for negative numbers."
    
    # Base case: 0! = 1
    if n == 0:
        return 1
    
    # Recursive case: n! = n * (n-1)!
    return n * factorial(n - 1)


# Test all cases
test_values = [0, 1, 5, 10, -3]

for val in test_values:
    result = factorial(val)
    print(f"factorial({val:3}) → {result}")