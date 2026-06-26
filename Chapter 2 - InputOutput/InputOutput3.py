import os

os.system("cls" if os.name =="nt" else "clear")

# Ask the user for their age
age = input("How old are you? ")

# Convert the input to an integer
age = int(age)

# Calculate next year's age
next_year = age + 1

# Print the result
print("Next year, you will be", next_year, "years old.")