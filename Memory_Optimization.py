# Task 5: Memory Optimization (Generator)
# Create:
# def square_generator(n):
# Yield squares instead of storing in list
# Compare:
# Normal list vs generator (print type)


# Normal List
def square_list(n):
    result = []
    for i in range(1, n + 1):
        result.append(i * i)
    return result

# Generator
def square_generator(n):
    for i in range(1, n + 1):
        yield i * i


# Comparison
normal  = square_list(5)
gen     = square_generator(5)

print("=== Type Comparison ===")
print(f"List type      : {type(normal)}")
print(f"Generator type : {type(gen)}")

print("\n=== List (all values stored at once) ===")
print(f"Values : {normal}")

print("\n=== Generator (values produced one at a time) ===")
for val in gen:
    print(f"  yielded → {val}")


# Memory Comparison
import sys

big_list = square_list(100_000)
big_gen  = square_generator(100_000)

print("\n=== Memory Usage (n = 100,000) ===")
print(f"  List size      : {sys.getsizeof(big_list):,} bytes")
print(f"  Generator size : {sys.getsizeof(big_gen):,} bytes")
