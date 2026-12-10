import random

# 1. Setup: Pick a secret number and track attempts
secret_number = random.randint(1, 50)
attempts = 0

print("Welcome to the Number Guessing Game!")
print("I am thinking of a number between 1 and 50.")

# 2. Game Loop: Keep asking until the player wins
while True:
    guess = int(input("\nTake a guess: "))
    attempts += 1

    # 3. Check the guess
    if guess < secret_number:
        print("Too low! Try again.")
    elif guess > secret_number:
        print("Too high! Try again.")
    else:
        print(f"You got it! The number was {secret_number}.")
        print(f"It took you {attempts} attempts.")
        break
