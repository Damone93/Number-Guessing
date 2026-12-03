# This is a number guessing game. The user can select a number between 1 and the max_number variable. 
# It will track attempts and generate a new number if the guess was correct.

import random

# Generate coin toss
max_number = 20  # Change this anytime to expand or shrink the range
numbers = [str(i) for i in range(1, max_number + 1)]
attempts = 0
result = random.choice(numbers) # Generates a random number

print("Welcome to the Number Guessing game")

# Game loop
while True:
    # Main menu for user guess
    user_guess = (input(f"Pick a number between 1-{max_number}\nOr type quit to exit\n").strip().title())
        
    # A way to quit the game
    if user_guess == "Quit":
        print("Thanks for playing")
        break
    
    # A way to catch non-valid input
    if user_guess not in numbers:
        print(f"Invalid input. Please type a number between 1-{max_number}")
        continue

    # Check if guess was correct or not
    attempts += 1
    if user_guess == result:
        print(f"Correct. You took {attempts} attempts")
        attempts = 0
        if len(numbers) > 1: # This avoids a loop if max_number is set to 1
            previous = result
            while result == previous: # This generates a new random number and avoids having the same number generated twice in a row
                result = random.choice(numbers)
        else:
            result = random.choice(numbers)
    else:
        print(f"Incorrect. This is attempt {attempts}\nTry again")