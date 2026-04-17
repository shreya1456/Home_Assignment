"""10.Create a program to design a dice guessing game with the following specifications:
I. The dice has values from 1 to 6.
II. The program should generate a random value for the dice roll.
III. The player should guess the dice value.
IV. If the guess is correct, show a smiling face.
V. If the guess is off by 1 (e.g., dice = 5, guess = 4), show a neutral face"""

import random

def dice_game():
    dice = random.randint(1, 6)
    guess = int(input("Guess the dice value (1-6): "))
    
    print(f"\nDice rolled : {dice}")
    print(f"Your guess  : {guess}")
    
    if guess == dice:
        print("Result      : 😊 Correct!")
    elif abs(guess - dice) == 1:
        print("Result      : 😐 So close!")
    else:
        print("Result      : 😞 Wrong!")

dice_game()