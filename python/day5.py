""" 
TasK 1
Project: Print numbers.
Requirements
Use a for loop to print numbers from 1 to 20.
"""

print("================================")
print("          TasK 1")
print("================================")

for i in range(1,21):
    print(i)

# -------------------------------------------------

""" 
TasK 2
Project: Even numbers.
Requirements
Print all even numbers between 1 and 50.
"""

print("================================")
print("          TasK 2")
print("================================")

for i in range(1 , 51):
    if i % 2 == 0:
        print(i)

# -------------------------------------------------

""" 
TasK 3
Project: Multiplication table.
Requirements
Ask the user for a number and print its multiplication table from 1 to 10.
"""

print("================================")
print("          TasK 3")
print("================================")

enter_num = int(input("Enter Number: "))

for i in range(1, 11): 
    print(enter_num , "x" , i , "=", i * enter_num)

# -------------------------------------------------

""" 
TasK 4
Project: Sum of numbers.
Requirements
Calculate the sum of numbers from 1 to 100 using a loop.
"""

print("================================")
print("          TasK 4")
print("================================")

total = 0

for number in range(1, 101):
    total += number
    print("Sum of Number: ", total)

# -------------------------------------------------

""" 
TasK 5
Project: Countdown.
Requirements
Use a while loop to print numbers from 10 down to 1, then print Time's up!.
"""

print("================================")
print("          TasK 5")
print("================================")

number = 10

while number >= 1:
    print("Count:", number)
    number -= 1
print("Time's up!")
    
# -------------------------------------------------

""" 
TasK 6
Project: Find a name.
Requirements
Use a loop to search for "Saad".
When found, print "User found!" and stop searching using break.
users = ["Ali", "Ahmed", "Saad", "Usman", "Bilal"]
"""

print("================================")
print("          TasK 6")
print("================================")

users = ["Ali", "Ahmed", "Saad", "Usman", "Bilal"]

for i in users:
    if i == "Saad":
        print("User Found")
        break
    print("Checking:", i)


# -------------------------------------------------

""" 
TasK 7
Project: Number guessing game.
Requirements
Now let's build a small interactive game using:
- Variables
- input()
- int()
- while loop
- if, elif, else
- break
How the game works
1. The computer has a secret number.
2. The player enters a guess.
3. Python checks whether the guess is too high or too low.
4. If the guess is correct, the game ends.
5. The game also limits the player to five attempts.
"""

print("================================")
print("          TasK 7")
print("================================")

number = 5
attempts = 3

print("Welcome to the Number Guessing Game!")
print("Guess a number between 1 and 10.")
print("You have 5 attempts.")

while attempts > 0:
    enter_num = int(input("Enter Number: "))
    if enter_num == number:
        print("Congratulations! You guessed correctly.")
        break

    elif enter_num < number:
        print("Too low! Try a higher number.")
        
    else:
        print("Too high! Try a lower number.")

    attempts -= 1

    print("Remaining Attempts: ", attempts)

if attempts == 0 and enter_num != number:
    print("Game over! The correct number was", number)