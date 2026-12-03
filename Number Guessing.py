import random

# Generate coin toss
max_number = 20  # Change this anytime to expand the range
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
    else:
        print(f"Incorrect. This is attempt {attempts}\nTry again")