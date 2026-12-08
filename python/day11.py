import requests

""" 
TasK 1
Project: GET request
Requirements
Fetch user information from:
https://jsonplaceholder.typicode.com/users/2
Print the user's name, email, and city.
"""

print("================================")
print("          TasK 1")
print("================================")

url= "https://jsonplaceholder.typicode.com/users/2"

response = requests.get(url)
user = response.json()
print("Status Code: ", response.status_code)
print("Name:", user["name"])
print("Email:", user["email"])
# print("City:", user["city"])

# -------------------------------------------------

""" 
TasK 2
Project: POSTrequest
Requirements
Send a new post to:
https://jsonplaceholder.typicode.com/posts
Include title, body, and userId.
"""

print("================================")
print("          TasK 2")
print("================================")

url = ("https://jsonplaceholder.typicode.com/posts")

post_data = {
    "title": "Learning Python",
    "body": "I am learning REST APIs.",
    "userId": 1
}

response = requests.post(url , json=post_data)

print ("Response: ", response.json())

# -------------------------------------------------

""" 
TasK 3
Project: Status codes
Requirements
Print the status code and handle unsuccessful responses using raise_for_status().
"""

print("================================")
print("          TasK 3")
print("================================")

url = ("https://jsonplaceholder.typicode.com/posts")

post_data = {
    "title": "Learning Python",
    "body": "I am learning REST APIs.",
    "userId": 1
}

response = requests.post(url , json=post_data)
response.raise_for_status()

print ("Status: ", response.status_code)
print ("Response: ", response.json())

# -------------------------------------------------

""" 
TasK 4
Project: Create
Requirements
def fetch_user(user_id):
    # Your code
    pass
The function should fetch and return user data.
"""

print("================================")
print("          TasK 4")
print("================================")

def fetch_user(user_id):
    url= f"https://jsonplaceholder.typicode.com/users/{user_id}"

    response = requests.get(url)
    response.raise_for_status()

    user_data = response.json()
    return user_data

user = fetch_user(1)
print("User Name:", user["name"])
print("Email:", user["email"])
print("City:", user["address"]["city"])