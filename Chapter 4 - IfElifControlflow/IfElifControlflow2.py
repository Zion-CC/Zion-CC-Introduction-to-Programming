import os

os.system("cls" if os.name =="nt" else "clear")

# Ask the user for their score
score = int(input("Enter your score: "))

# Decide the grade base on the score
if score >= 90:
    print("Grade: A+")
elif score >= 75:
    print("Grade: B+")
else:
    print("Grade: C+")