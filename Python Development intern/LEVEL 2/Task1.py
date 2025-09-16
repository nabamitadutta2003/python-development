import random

def guess_number():
    print("\t\t\t\t Number Guessing Game")
    print("\t\t\t\t------------------------")

    number = random.randint(1, 100)

    while True:
        guess = int(input("Guess the number between 1 and 100: "))

        if guess == number:
            print(f"🎉 Congratulations! You guessed the correct number: {number}")
            break
        elif guess < number:
            print("Too Low! Try again")
        else:
            print("Too High! Try again")

    play_again = input("Do you want to play again? (yes/no): ").lower()
    if play_again == 'yes':
        guess_number()
    else:
        print("👋 Thank you for playing!!")

guess_number()

