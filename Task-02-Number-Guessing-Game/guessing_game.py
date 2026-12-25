"""Number guessing game with attempt tracking and scoring."""
import random


def play():
    secret = random.randint(1, 100)
    attempts = 0
    print("Guess the number between 1 and 100. Type q to quit.")
    while True:
        raw = input("Your guess: ").strip()
        if raw.lower() == "q":
            print(f"The number was {secret}. Better luck next time!")
            return
        try:
            guess = int(raw)
        except ValueError:
            print("Enter a whole number between 1 and 100.")
            continue
        if not 1 <= guess <= 100:
            print("Your guess must be between 1 and 100.")
            continue
        attempts += 1
        if guess < secret:
            print("Too low!")
        elif guess > secret:
            print("Too high!")
        else:
            score = max(0, 100 - (attempts - 1) * 10)
            print(f"Correct! Attempts: {attempts} | Score: {score}")
            return


if __name__ == "__main__":
    play()
