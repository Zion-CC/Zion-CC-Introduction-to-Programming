import os
os.system("cls")

# Loop to make the program repeat
while True:

    # Ask the user to enter their age
    age = int(input("Enter your age (0 to exit): "))

    # Check if the user wants to exit the program
    if age == 0:
        print("Program ended.")
        break
    #Check if the age is between 1 and 17
    if 1 <= age <= 17:
        print("You are underage.")

    # Check if the age is between 18 and 59
    elif 18 <= age <= 59:
        print("You are an adult.")

    # If the age is outside valid range
    else:
        print("Invalid age.")