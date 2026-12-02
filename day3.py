""" 
TasK 1
Project: Create a bill calculator for a customer purchasing products.
Requirements
Your program should:
1. Ask the customer for their name.
2. Ask for the product name.
3. Ask for product price.
4. Ask for quantity.
5. Calculate the total price.
6. Calculate a 10% discount.
7. Calculate the final bill.
8. Display a formatted invoice.
"""
user_name = input("Enter Name: ")
product_name = input("Enter Product Name: ")
product_price = float(input("Enter Product Price: "))
quantity = int(input("Enter Quantity: "))

total_price = product_price * quantity
discount = total_price * 10 / 100
final_bill = total_price - discount

# Display invoice
print("================================")
print("          CUSTOMER INVOICE")
print("================================")
print(f"Name: {user_name}")
print(f"Product Name: {product_name}")
print(f"Product Price: {product_price}")
print(f"Quantity: {quantity}")
print("--------------------------------")
print(f"Total Price: {total_price:.2f}")
print(f"Discount: {discount:.2f}")
print(f"Total Bill After Discount: {final_bill:.2f}")
print("================================")
print("       THANK YOU!")
print("================================")

# -------------------------------------------------

""" 
TasK 2
Project: Create two variables. Check whether the user meets the minimum age requirement using a comparison operator.
age = 25
min_age = 18
"""
age = 25
min_age = 18
print("================================")
print("          TasK 2")
print("================================")
print (age >= min_age)

# -------------------------------------------------

""" 
TasK 3
Project: Login validation. Check whether both username and password match the correct credentials using "and".
username = Saad
password = 123456
"""
username = "Saad"
password = "123456"
print("================================")
print("          TasK 3")
print("================================")
print (username == "Saad" and password == "123456")

# -------------------------------------------------

""" 
TasK 4
Project: String manipulation. 
message = "  welcome to python programming  "
Requirements:
- Remove surrounding spaces.
- Convert the text to uppercase.
- Replace Python with AI.
- Display the final result.
"""
message = "  welcome to python programming  "
message = message.strip()
message = message.upper()
message = message.replace("PYTHON", "AI")

print("================================")
print("          TasK 4")
print("================================")

print (message)

# -------------------------------------------------

""" 
TasK 5
Project: Email checking. 
email = "saad@gmail.com"
Requirements:
Use in and endswith() to check:
- Whether the email contains @.
- Whether the email ends with .com.
"""

email = "saad@gmail.com"
print("================================")
print("          TasK 5")
print("================================")
print ("@" in email)
print (email.endswith(".com"))

# -------------------------------------------------

""" 
TasK 6
Project: Create. 
text = "ARTIFICIAL INTELLIGENCE"
Requirements:
Extract:
- First 10 characters.
- Last 12 characters.
- Reverse the complete string.
"""

text = "ARTIFICIAL INTELLIGENCE"
print("================================")
print("          TasK 6")
print("================================")
print(text[:10])
print(text[12:])
print(text[::-1])