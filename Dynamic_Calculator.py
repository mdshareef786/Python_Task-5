# Task 2: Dynamic Calculator (*args)
# Create:
# def calculate_total(*numbers):
# Return sum of all numbers
# Accept unlimited inputs
# Bonus:
# Also return average


def calculate_total(*numbers):
    total = sum(numbers)
    avg = total / len(numbers)
    return total, avg

total, avg = calculate_total(1, 2, 3, 4, 5, 6)

print(f"Total    : {total}")
print(f"Average  : {avg}")