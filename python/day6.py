""" 
TasK 1
Project: List
Requirements
Create a list of 5 names. Print the first and last names.
"""

print("================================")
print("          TasK 1")
print("================================")

user = ["Saad", "Usman", "Arbaz", "Faiz", "Ahmed",]
print(user[0],user[-1])

# -------------------------------------------------

""" 
TasK 2
Project: Add and update
Requirements
Add a new name using append(). Update the second name.
"""

print("================================")
print("          TasK 2")
print("================================")

user = ["Saad", "Usman", "Arbaz", "Faiz", "Ahmed",]
user.append("Luqman")
user[1]= "Mehwish"
print(user)

# -------------------------------------------------

""" 
TasK 3
Project: Remove
Requirements
Remove one name from your list using remove().
"""

print("================================")
print("          TasK 3")
print("================================")

user = ["Saad", "Usman", "Arbaz", "Faiz", "Ahmed",]
user.remove("Faiz")
print(user)

# -------------------------------------------------

""" 
TasK 4
Project: Tuple
Requirements
Create a tuple of 5 programming languages. Print the third language.
"""

print("================================")
print("          TasK 4")
print("================================")

language = ("HTML", "CSS", "Javascript", "Python", "Node")
print(language[2])

# -------------------------------------------------

""" 
TasK 5
Project: Set
Requirements
Create a set containing duplicate numbers. Print the unique numbers.
"""

print("================================")
print("          TasK 5")
print("================================")

number = {10, 20, 30, 20, 40, 50}
print(number)

# -------------------------------------------------

""" 
TasK 6
Project: Dictionary
Requirements
Create a user dictionary with name, age, email, and profession. Print each value.
"""

print("================================")
print("          TasK 6")
print("================================")

user = {
        "name": "Saad",
        "age": 25,
        "email": "abc@gmail.com",
        "profession": "IT Developer",
    }

print("Name: ", user["name"])
print("Age: ", user["age"])
print("Email: ", user["email"])
print("Profession: ", user["profession"])

"""
for key , value in user.items():
    print(key,":", value)
"""

# -------------------------------------------------

""" 
TasK 7
Project: Search
Requirements
Search for a particular name in a list using a for loop and break.
"""

print("================================")
print("          TasK 7")
print("================================")

user = ["Saad", "Usman", "Arbaz", "Faiz", "Ahmed"]
# search_name = input("Enter Name: ")
search_name = "Saad"

for name in user:
    if name == search_name:
        print("User Found", name)
        break
else:
    print("User Not Found")

# -------------------------------------------------

""" 
TasK 8
Project: Mini project
Requirements
Create a product dictionary with product name, price, and quantity. Calculate the total price.
"""

print("================================")
print("          TasK 8")
print("================================")

product = {
    "product_name" : "Alpha Laptop",
    "product_price" : 10000,
    "product_quantity" : 2,
}

total_price = product["product_price"] * product["product_quantity"]

print ("Total Price: ", total_price)

# -------------------------------------------------

""" 
TasK 9
Project: Student Management System
Requirements
Create a small program that can:
1. Add a student.
2. Display all students.
3. Search for a student.
4. Delete a student.
5. Exit the program.
We'll use a list of dictionaries.
"""

print("================================")
print("          TasK 9")
print("================================")

students = []
while True:
    print("================================")
    print ("1. Add a student.")
    print ("2. Display all students.")
    print ("3. Search for a student.")
    print ("4. Delete a student.")
    print ("5. Exit the program.")

    choice = input("Enter your choice: ")
    if choice == "1":
        enter_name = input("Enter Name: ")
        enter_age = input("Enter Age: ")
        enter_profession = input("Enter Profession: ")

        student = {
            "name" : enter_name,
            "age" : enter_age,
            "profession" : enter_profession
        }

        students.append(student)
        print("Student Added Successfully")
    elif choice == "2":
        if len(students) == 0: 
            print("No Student found.")
        else:
            for key , value in student.item():
                print(key,":", value)
    elif choice == "3":
        enter_name = input("Enter Name: ")
        found = False
        if enter_name not in students:
            print("No Student found")
        else:
            for student in students:
                if(student[name].lower() == enter_name.lower()):
                    print("Student Found!")
                    print(student)
                    found = True
                    break
    elif choice == "4":
        enter_name = input("Enter Name: ")
        for student in students:
            if(student[name].lower() == enter_name.lower):
                students.remove(student)
                print("Student Deleted Successfully!")
                break
        else:
            print("Studen not Found")
    elif choice == "5":
        print("Thank you fro using the system.")
        break
    else:
        print("Invalid choice. Try again.")