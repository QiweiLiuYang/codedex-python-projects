from math import pi

print("Select the shape to calculate the area:")
print("1. Square")
print("2. Rectangle")
print("3. Triangle")
print("4. Circle")
option = 0
while option not in (1, 2, 3, 4):
    option = int(input("Enter the option: "))

area = 0

if option == 1:
    side = int(input("Enter the side length of the square: "))
    area = side * side
elif option == 2:
    length = int(input("Enter the length of the rectangle: "))
    width = int(input("Enter the width of the rectangle: "))
    area = length * width
elif option == 3:
    height = int(input("Enter the height of the triangle: "))
    base = int(input("Enter the base of the triangle: "))
    area = (height * base)/2
elif option == 4:
    radius = int(input("Enter the radius of the circle: "))
    area = pi*radius*radius

print(f"The result of your request is: {area}")