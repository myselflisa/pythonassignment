#Create a number guessing game using functions and loops.
import random
def number_guessing_game():
    secret_number=random.randint(1,100)
    while True:
        guess=int(input("Guess a number beyween 1 and 100:"))
        if guess<secret_number:
            print("Too Close!Try Again..")
        elif guess>secret_number:
            print("Too High!Try Again...")
        else:
            print("Congratulations!!You guessed the correct number.")
            break
number_guessing_game()
    