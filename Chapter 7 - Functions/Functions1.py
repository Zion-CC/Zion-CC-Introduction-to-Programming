import os
os.system("cls")

def calculate_area(radius):
    pi = 3.14159
    area = pi * radius * radius
    return area

result = calculate_area(7)
print("The area of the circle is:", result)