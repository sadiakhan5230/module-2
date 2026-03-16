import random

# Generate a 3-digit code (numbers between 0 and 9)
code1 = random.randint(0, 9)
code2 = random.randint(0, 9)
code3 = random.randint(0, 9)

# Generate a 4-digit code (numbers between 1 and 6)
code4 = random.randint(1, 6)
code5 = random.randint(1, 6)
code6 = random.randint(1, 6)
code7 = random.randint(1, 6)

# Print the codes
print("3-digit combination:", code1, code2, code3)
print("4-digit combination:", code4, code5, code6, code7)
