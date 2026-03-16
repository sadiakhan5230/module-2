# Program to convert medieval mass units to kilograms and grams

# Ask the user for input
talents = float(input("Enter talents: "))
pounds = float(input("Enter pounds: "))
lots = float(input("Enter lots: "))

# Conversion values
lot_in_grams = 13.3
pound_in_lots = 32
talent_in_pounds = 20

# Convert everything to grams
total_lots = (talents * talent_in_pounds * pound_in_lots) + (pounds * pound_in_lots) + lots
total_grams = total_lots * lot_in_grams

# Convert grams to kilograms and remaining grams
kilograms = int(total_grams // 1000)
grams = total_grams % 1000

# Print the result
print("The weight in modern units:")
print(kilograms, "kilograms and", round(grams, 2), "grams.")