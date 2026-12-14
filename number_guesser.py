import random


while True:
    secret_number = random.randint(1, 100)
    max_attempts = 7
    attempts = 0

    print("WELCOME TO THE NUMBER GUESSING GAME!")

    while True:
        try:
            guess = int(input("Guess the number between 1 and 100: "))
        except ValueError:
            print("Please enter a valid number")
            continue

        attempts += 1

        if guess > secret_number:
            print("Too high! Try again")

        elif guess < secret_number:
            print("Too low! Try again")

        else:
            print("Congragulations! You have guessed the correct number")
            break

        if attempts > max_attempts:
            print(
                f"Game Over! You used all {max_attempts} attempts. The secret number was {secret_number}"
            )
            break

    play_again = input("\n Do you want to play again? (yes/no) :").lower()

    if play_again != "yes" and play_again != "y":
        print("Thanks for playing! Goodbye.")
        break
