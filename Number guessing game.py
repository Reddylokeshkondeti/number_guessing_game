import random

MAX_ATTEMPTS = 7
LOW = 1
HIGH = 100


def get_valid_guess():
    """Keep asking the player until they enter a valid whole number."""
    while True:
        guess = input("Enter your guess: ")
        if guess.isdigit():
            return int(guess)
        else:
            print("Please enter a valid whole number.")


def play_game():
    secret_number = random.randint(LOW, HIGH)
    attempts_used = 0
    guessed_correctly = False

    print(f"\nI'm thinking of a number between {LOW} and {HIGH}. You have {MAX_ATTEMPTS} attempts.\n")

    while attempts_used < MAX_ATTEMPTS:
        attempts_used += 1
        print(f"Attempt {attempts_used}:")
        guess = get_valid_guess()

        if guess == secret_number:
            print(f"Correct! You guessed it in {attempts_used} attempts.\n")
            guessed_correctly = True
            break
        elif guess < secret_number:
            print("Too Low\n")
        else:
            print("Too High\n")

    if not guessed_correctly:
        print(f"Game Over! You used all {MAX_ATTEMPTS} attempts.")
        print(f"The correct number was {secret_number}.\n")


def main():
    print("Welcome to the Number Guessing Game!")

    play_again = "yes"
    while play_again == "yes":
        play_game()
        play_again = input("Do you want to play again? (yes/no): ").strip().lower()

    print("\nThanks for playing! Goodbye.")


if __name__ == "__main__":
    main()
