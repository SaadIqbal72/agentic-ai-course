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

import requests

url= "https://jsonplaceholder.typicode.com/users/1"

response = requests.get(url)
user = response.json()
print("Status Code: ", response.status_code)
print("Name:", user["name"])

 
# -------------------------------------------------
