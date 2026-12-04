""" 
TasK 1
Project: Create a simple user profile application.
Requirements:
- Store the user's name.
- Store their age.
- Store their profession.
- Store their salary.
- Store their account status.
- Display all information.
- Display the data type of each variable.
"""

# Data Store
user_name = "Saad"
user_age = 33
user_profession = "IT Engineer"
user_salary = 100000
user_status = "Active"

# Display Data
print(f"User Name: {user_name}")
print(f"User Age: {user_age}")
print(f"User Profession: {user_profession}")
print(f"User Salary: {user_salary}")
print(f"User Status: {user_status}")

# Display Data Type
print(type(user_name))
print(type(user_age))
print(type(user_profession))
print(type(user_salary))


# --------------------------------------------------------

""" 
TasK 2
Project: Now modify the project so that the user can enter their own information.
"""
user_name = input("Enter your Name: ")
user_age = input("Enter your Age: ")
user_profession = input("Enter your Profession: ")
user_salary = input("Enter your Salary: ")
age = int(user_age)

print(f"Name: {user_name}")
print(f"Age: {age}")
print(f"Profession: {user_profession}")
print(f"Salary: {user_salary}")

# --------------------------------------------------------

""" 
TasK 3
Project: Create two variables:
Display:
- Addition
- Subtraction
- Multiplication
- Division
- Remainder
"""

num_1 = 4
num_2 = 2

addition = num_1 + num_2
subtraction = num_1 - num_2
multiplication = num_1 * num_2
division = num_1 / num_2
remainder = num_1 % num_2

print("Addition: ", addition)
print("Subtraction: ", subtraction)
print("Multiplication: ", multiplication)
print("Division: ", division)
print("Remainder: ", remainder)

# --------------------------------------------------------

""" 
TasK 4
Project: Convert the values:
Requirements:
- Convert age to integer.
- Convert price to string.
- Convert rating to integer.
- Display all converted data types.
"""

age = "35"
price = 150
rating = 4.8

new_age = int(age)
new_price = str(price)
new_rating = int(rating)

print("Old Age: ", type(age))
print("Old Price: ", type(price))
print("Old Rating: ", type(rating))

print("New Age: ", type(new_age))
print("New Price: ", type(new_price))
print("New Rating: ", type(new_rating))