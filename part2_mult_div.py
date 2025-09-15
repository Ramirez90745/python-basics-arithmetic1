# Part 2: Multiplication and Division of two numbers

# Ask the user to input two numbers
num1 = float(input("Enter the first number: "))
num2 = float(input("Enter the second number: "))

# Perform multiplication and division
product = num1 * num2

# Handle division by zero safely
if num2 != 0:
    quotient = num1 / num2
    print("The product of", num1, "and", num2, "is:", product)
    print("The quotient of", num1, "divided by", num2, "is:", quotient)
else:
    print("The product of", num1, "and", num2, "is:", product)
    print("Division by zero is not allowed.")
