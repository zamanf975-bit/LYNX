# simple_guess.py
import random

def play_game():
    secret = random.randint(1, 100)
    attempts = 0

    print("I'm thinking of a number between 1 and 100.")
    while True:
        guess_str = input("Enter your guess: ").strip()
        if not guess_str.isdigit():
            print("Please type a whole positive number.")
            continue

        guess = int(guess_str)
        attempts += 1

        if guess < secret:
            print("Too low.")
        elif guess > secret:
            print("Too high.")
        else:
            print(f"Correct! You found it in {attempts} attempt{'s' if attempts != 1 else ''}.")
            break

if __name__ == "__main__":
    play_game()
