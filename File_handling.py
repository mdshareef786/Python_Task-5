# Task 7: File Handling
# Create file: team_data.txt
# Write user details into file
# Read and display content
# Bonus:
# Check if file is closed

# Read Aand Display
print("=== Reading team_data ===\n")

with open("team_data.txt", "r") as file:
    content = file.read()
    print(content)
    
# Check if file is closed
print(f"File closed? → {file.closed}")