

import random

# Replay loop
while True:

    secret_number = random.randint(1, 100)

    max_attempts = 7
    attempts = 0
    score = 100
    penalty = 10

    print("\nWelcome to Number Guessing Game!")
    print("Guess a number between 1 and 100.")

    while attempts < max_attempts:

        try:
            guess = int(input("Enter your guess: "))

            if guess < 1 or guess > 100:
                print("Please enter a number between 1 and 100!")
                continue

        except ValueError:
            print("Please enter a valid whole number!")
            continue

        attempts += 1

        if guess == secret_number:
            print("Congratulations! You guessed correctly!")
            break

        else:
            score -= penalty

            if guess > secret_number:
                print("Too High! Try again.")
            else:
                print("Too Low! Try again.")

    if guess != secret_number and attempts == max_attempts:
        print("Game Over!")
        print("Secret number was:", secret_number)

    print("Attempts used:", attempts)
    print("Your score:", score)

    # Ask to play again
    play_again = input("Do you want to play again? (yes/no): ").lower()

    if play_again != "yes":
        print("Thank you for playing!")
        break
