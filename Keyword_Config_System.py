# Task 3: Keyword Config System (**kwargs)
# Create:
# def system_config(**settings):
# Print all key-value pairs
# Example:
# mode: debug
# version: 1.0


def system_config(**settings):
    print("=== System Configuration ===")
    for key, value in settings.items():
        print(f"{key}: {value}")
    print("============================")

# Example calls
system_config(
    mode="debug",
    version=1.0,
    max_users=100,
    theme="dark",
    language="python"
)    
