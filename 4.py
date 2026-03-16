# Program to calculate sum, product, and average of three integers

# Ask the user to enter three integer numbers
num1 = int(input("Enter first number: "))
num2 = int(input("Enter second number: "))
num3 = int(input("Enter third number: "))

# Calculate sum, product, and average
sum_numbers = num1 + num2 + num3
product = num1 * num2 * num3
average = sum_numbers / 3

# Print the results
print("Sum:", sum_numbers)
print("Product:", product)
print("Average:", average)
