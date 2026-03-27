# Task 1: User Info Manager (Functions + Dictionary)
# Create a function:
# def create_user(name, age, role):
# Return user as a dictionary
# Store multiple users in a list
# Print all users
# Add:
# Format names using .title()


def create_user(name, age, role):
    return {
        "name": name.title(),
        "age": age,
        "role": role
    }

users = [
    create_user("bahubhali", 28, "developer"),
    create_user("kattapa", 34, "designer"),
    create_user("sivagamini", 25, "manager"),
]

for user in users:
    print(user)