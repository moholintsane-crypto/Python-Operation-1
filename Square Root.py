import math

# Prompt the user for input and convert it to a float
num_str = input("Enter a number to find its square root: ")
num = float(num_str)

# Check if the number is negative to avoid a ValueError with math.sqrt()
if num >= 0:
    # Calculate the square root using math.sqrt()
    square_root = math.sqrt(num)
    # Print the result using an f-string
    print(f"The square root of {num} is {square_root}")
else:
    print(f"Cannot compute the square root of a negative number in real numbers.")