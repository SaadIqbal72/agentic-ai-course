""" 
TasK 1
Project: Even or odd.
Requirements
Ask the user to enter a number.
- If the number is divisible by 2, print Even.
- Otherwise, print Odd.
"""

print("================================")
print("          TasK 1")
print("================================")

enter_number = int(input("Enter Number: "))
if(enter_number % 2 == 0):
    print("Even Number")
else:
    print("Odd Number")

# -------------------------------------------------

""" 
TasK 2
Project: Positive, negative or zero.
Requirements
Ask the user to enter a number.
Display one of these messages:
- Positive number
- Negative number
- Zero
"""

print("================================")
print("          TasK 2")
print("================================")

enter_number = int(input("Enter Number: "))
if(enter_number > 0):
    print("Positive Number")
elif (enter_number < 0):
    print("Negative Number")
else:
    print("Zero")

# -------------------------------------------------

""" 
TasK 3
Project: Student grading system.
Requirements
Ask the user to enter marks.
Marks	Grade
90–100	A+
80–89	A
70–79	B
60–69	C
50–59	D
Below 50	Fail

Also handle marks below 0 or above 100 as invalid.
"""

print("================================")
print("          TasK 3")
print("================================")

enter_number = int(input("Enter Number: "))
if enter_number < 0 or enter_number > 100:
    print("Invalid Marks")
elif enter_number >= 90:
    print("A+")
elif enter_number >= 80:
    print("A")
elif enter_number >= 70:
    print("B")
elif enter_number >= 60:
    print("C")
elif enter_number >= 50:
    print("D")
else:
    print("Fail")

# -------------------------------------------------

""" 
TasK 4
Project: Simple discount calculator.
Requirements
Ask the customer to enter the shopping amount.
- Amount greater than or equal to 10,000: 20% discount.
- Amount greater than or equal to 5,000: 10% discount.
- Otherwise: No discount.
Display the final amount after discount.
"""

print("================================")
print("          TasK 4")
print("================================")

enter_amount = int(input("Enter Amount: "))

if enter_amount >= 10000:
    discount_amount = enter_amount * 20 /100
    total_amount = enter_amount - discount_amount
    print("Discount Avail 20%: ", discount_amount)
    print("Total Amount: ", total_amount)
elif enter_amount >= 5000:
    discount_amount = enter_amount * 10 /100
    total_amount = enter_amount - discount_amount
    print("Discount Avail 10%: ", discount_amount)
    print("Total Amount: ", total_amount)
else:
    print("No discount")
    print("Total Amount", enter_amount)

# -------------------------------------------------

""" 
TasK 5
Project: Create a login system.
Requirements
Ask the user for their username and password.
- Both correct: Login successful
- Username incorrect: Invalid username
- Password incorrect: Invalid password
"""

print("================================")
print("          TasK 5")
print("================================")

correct_username = "admin"
correct_password = "12345"

username = input("Enter Name: ")
password = input("Enter Password: ")

if correct_username != username:
    print("Invalid Username")
elif correct_password == password:
    print("Invalid Password")
else:
    print("Login successful")
