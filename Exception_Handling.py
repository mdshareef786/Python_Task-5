# Task 6: Exception Handling Module
# Take input:
# numerator
# denominator
# Handle:
# divide by zero
# invalid input
# Always print:
# Program Completed

def divide(numerator, denominator):
    try:
        result = numerator / denominator
        print(f"  Result : {numerator} / {denominator} = {result}")
        return result

    except ZeroDivisionError:
        print("  Error  : Cannot divide by zero!")

    except TypeError:
        print("  Error  : Invalid input — numbers only!")

    finally:
        print("  Program Completed")          # always runs ✅


# Test Cases
print("=== Test 1: Valid Input ===")
divide(10, 2)

print("\n=== Test 2: Divide by Zero ===")
divide(5, 0)

print("\n=== Test 3: Invalid Input (string) ===")
divide("ten", 2)

print("\n=== Test 4: Invalid Input (None) ===")
divide(9, None)


# Interactive Mode 
print("\n" + "="*40)
print("      INTERACTIVE CALCULATOR")
print("="*40)

try:
    num   = float(input("  Enter numerator   : "))
    denom = float(input("  Enter denominator : "))
    divide(num, denom)

except ValueError:
    print("  Error  : Please enter valid numbers!")
    print("  Program Completed")
