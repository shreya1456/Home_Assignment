"""Write a number guessing game in Python with the following rules:
• The computer generates a random number between 1 and 50.
• The user must guess the number.
• After each guess, the program tells the user whether the guess is too high, too low,
or correct.
• The user gets a maximum of 7 attempts."""

import random

number = random.randint(1, 50)
attempts = 7

for i in range(attempts):
    guess = int(input(f"Attempt {i+1}: Enter your guess: "))

    if guess == number:
        print("Correct! You win!")
        break
    elif guess < number:
        print("Too low!")
    else:
        print("Too high!")
else:
    print("Better luck next time!")
    print("The number was:", number)