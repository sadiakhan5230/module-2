# Program to calculate the perimeter and area of a rectangle

# Ask the user for length and width
length = float(input("Enter the length of the rectangle: "))
width = float(input("Enter the width of the rectangle: "))

# Calculate perimeter and area
perimeter = 2 * (length + width)
area = length * width

# Print the results
print("Perimeter of the rectangle is:", perimeter)
print("Area of the rectangle is:", area)
