""" 
TasK 1
Project: Write a file
Requirements
Task: Create a file named student.txt and save:
- Your name
- Your age
- Your programming skills
"""

print("================================")
print("          TasK 1")
print("================================")

with open("student.txt", "w") as file:
    file.write("Name: Saad\n")
    file.write("Age: 35\n")
    file.write("Programming Skills: HTML, CSS, JavaScript, Vue.js, Python\n")
print("Information saved Successfully!")

# -------------------------------------------------

""" 
TasK 2
Project: Read a file
Requirements
Read student.txt and display all its contents.
"""

print("================================")
print("          TasK 2")
print("================================")

with open("student.txt","r") as file:
    content = file.read()
    print(content)

# -------------------------------------------------

""" 
TasK 3
Project: Append data
Requirements
Add a new line to student.txt without deleting its existing contents.
"""

print("================================")
print("          TasK 3")
print("================================")

with open("student.txt", "a") as file:
    file.write("Salary: 20000")

print("File Updated Successfully")

# -------------------------------------------------

""" 
TasK 4
Project: JSON
Requirements
Create a dictionary containing:
- name
- experience
- skills
- goal
Save it to profile.json, then read it back and print the goal.
"""

print("================================")
print("          TasK 4")
print("================================")

import json
profile = {
    "name" : "Saad",
    "experience" : "8 Years",
    "skills" : "Html, Css, JS, Bootstrap",
    "goal" : "Become an AI Developer",
}

with open("profile.json", "w") as file:
    json.dump(profile, file, indent=4)

with open("profile.json", "r") as file:
    content = file.read()

print(content)

# -------------------------------------------------

""" 
TasK 5
Project: Error handling
Requirements
Try to read data.txt. If it doesn't exist, display:
Sorry, file not found!
"""

print("================================")
print("          TasK 5")
print("================================")

try:
    with open("data.txt", "r") as file:
        content = file.read()
        print(content)
except(FileNotFoundError):{
    print("Sorry, file not found!")
}