import random

print("\t\t\t\t Number Guesser")
print("\t\t\t\t------------------------")

def feedback(guess, number, min_num, max_num):
    range_size = max_num - min_num
    if abs(guess - number) > range_size*0.2:  
        if guess < number:
            print("Too Low! Try again")
        else:
            print("Too High! Try again")
    else:  
        print("Low! Try again" if guess < number else "High! Try again")

def guess_the_number(min_num, max_num):
    number = random.randint(min_num, max_num)

    while True:
        guess = int(input(f"Guess the number between {min_num} and {max_num}: "))

        if guess == number:
            print(f"🎉 Congratulations!! You guessed the correct number: {number}")
            break
        else:
            feedback(guess, number, min_num, max_num)
    play_again = input("Wanna play again? (yes/no): ").lower()
    if play_again == 'yes':
        min_range = int(input("Enter the minimum range: "))
        max_range = int(input("Enter the maximum range: "))
        guess_the_number(min_range, max_range)
    else:
        print("👋 Thank you for playing!!")
        
guess_the_number(1, 100)