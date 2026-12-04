""" 
TasK 1
Project: Import modules
Requirements
Import the random module and generate a random number between 1 and 100.
"""

print("================================")
print("          TasK 1")
print("================================")

import random

random_number = random.randint(1,100)

print("Random Number: ", random_number)

# -------------------------------------------------

""" 
TasK 2
Project: Custom module
Requirements
Create operations.py with three functions:
- add()
- subtract()
- multiply()
Import and use them in main.py.
"""

print("================================")
print("          TasK 2")
print("================================")

from operations import addition, subtraction , multiplication

num_1 = 25
num_2 = 15

print("Addition", addition(num_1 , num_2))
print("Subtraction", subtraction(num_1 , num_2))
print("Multiplication", multiplication(num_1 , num_2))

# -------------------------------------------------

""" 
TasK 3
Project: Handle invalid input
Requirements
Ask the user for two numbers and divide them. Handle:
- Non-numeric input
- Division by zero
"""

print("================================")
print("          TasK 3")
print("================================")


try:
    num_1 = float(input("Enter Number 1: "))
    num_2 = float(input("Enter Number 2: "))
    result = num_1 / num_2
    print("Result", result)

except ValueError:
    print("Error:Please Enter numeric Value")

except ZeroDivisionError:
    print("Error: Cannot divide by zero.")

# -------------------------------------------------

""" 
TasK 4
Project: Use else and finally
Requirements
Write a program that accepts a number, displays its square if valid, and always prints "Program finished!"
"""

print("================================")
print("          TasK 4")
print("================================")

try:
    number = float(input("Enter Number: "))
except ValueError:
    print("Error:Please Enter numeric Value ")
else:
    square = number ** 2
    print("Square: ", square)
finally:
    print("Program finished!")

# -------------------------------------------------

""" 
TasK 5
Project: Raise an exception
Requirements
Create a function check_age(age). Raise a ValueError if age is below zero.
"""

print("================================")
print("          TasK 5")
print("================================")

def check_age(age):
    try:
        if age < 0:
            raise ValueError("Age cannot be below zero.")

        print("Valid Age: ", age)
    except ValueError as error:
        print("Error: ", error)

check_age(20)
check_age(-5)

""" 
TasK 6
Project: Reusable calculator
Requirements
Put addition, subtraction, multiplication, and division functions inside operations.py.
Import those functions into main.py.
Ask the user for two numbers and an operator.
Handle invalid numbers and division by zero.
Print the final result.
"""

print("================================")
print("          TasK 6")
print("================================")