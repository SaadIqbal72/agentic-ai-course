""" 
TasK 1
Project: Greeting
Requirements
Create a function called greet_user(name) that prints a welcome message.
"""

print("================================")
print("          TasK 1")
print("================================")

def greet_user(name):
    print("Welcome", name)

greet_user("Saad")

# -------------------------------------------------

""" 
TasK 2
Project: Addition
Requirements
Create add_numbers(a, b) and return the sum of two numbers.
"""

print("================================")
print("          TasK 2")
print("================================")

def add_numbers(a,b):
    return a + b

result= add_numbers(10, 20)

print("Sum: ", result)

# -------------------------------------------------

""" 
TasK 3
Project: Even or Odd
Requirements
Create a function that accepts a number and returns 'Even' or 'Odd'.
"""

print("================================")
print("          TasK 3")
print("================================")

def even_odd(number):
    if number % 2 == 0:
        return "Even"
    else:
        return "Odd"

result = even_odd(11)

print(result)

# -------------------------------------------------

""" 
TasK 4
Project: Default argument
Requirements
Create calculate_area(length, width=10). Return length multiplied by width.
"""

print("================================")
print("          TasK 4")
print("================================")

def calculate_area(length, width=10):
    return ( length * width )

result = calculate_area(70)

print ("Calculated Area", result)

# -------------------------------------------------

""" 
TasK 5
Project: Maximum number
Requirements
Create a function that accepts three numbers and returns the largest number.
"""

print("================================")
print("          TasK 5")
print("================================")

def max_num(a, b , c):
    if a > b and a > c:
        return a
    elif b > a and b > c:
        return b
    else:
        return c

result = max_num(70 , 50 , 20)
print("Max Number: ", result)

# -------------------------------------------------

""" 
TasK 6
Project: Keyword arguments
Requirements
Create a function with name, age, and profession. Call it using keyword arguments in a different order.
"""

print("================================")
print("          TasK 6")
print("================================")

def user_detail(name, age, profession):
    return {
            "name" : name, 
            "age" : age,
            "profession" : profession
        }
result = user_detail (
        name = "Saad", 
        age= 35, 
        profession= "IT Engn"
    )
print("Name: ", result["name"] )
print("Age: ", result["age"] )
print("Profession: ", result["profession"] )

# -------------------------------------------------

""" 
TasK 7
Project: Lambda
Requirements
Create a lambda function that calculates the square of a number.
"""

print("================================")
print("          TasK 7")
print("================================")

square = lambda number : number * number

print (square(7))

# -------------------------------------------------

""" 
TasK 8
Project: Mini project
Requirements
Create a product dictionary with name, price, and quantity. Use a function to calculate and return the total price.
"""

print("================================")
print("          TasK 8")
print("================================")

product = {
    "name" : "Laptop",
    "price" : 2000,
    "quantity" : 4
}

def total_price ():
    return (product["price"] * product["quantity"])

result = total_price()

print ("Prouct Name: ", product["name"])
print ("Total Price: ", result)

# -------------------------------------------------

""" 
TasK 9
Project: Multiple Products Calculator
Create a list containing three product dictionaries.
Requirements
Each product should have a name, price, and quantity.
Create a function to calculate each product's total.
Use a for loop to calculate the grand total.
Print the final bill.
"""

print("================================")
print("          TasK 9")
print("================================")


products = [
    {
        "name" : "Laptop",
        "price" : 25000,
        "quantity": 2
    },
    {
        "name" : "Mobile",
        "price" : 20000,
        "quantity": 2
    },
    {
        "name" : "Tab",
        "price" : 5000,
        "quantity": 2
    }
]

def price_calculation (product):
    return(product["price"] * product["quantity"])

grand_total = 0

for product in products:
    result = price_calculation(product)
    print ("Product Name: ", product["name"])
    print("Total:", result)
    grand_total += result
print("================================")
print("Grand Total:", grand_total)