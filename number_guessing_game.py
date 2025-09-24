# .......................Number Guessing Game.............................

# First we have to import a python build-in library called random which will take random numbers from 1 to 10 using the random randint command.

import random
secret_number = random.randint(1, 10)
guess_number = int(input("Guess any number between 1 to 10: "))

# ....................Use while loop because until writing the correct number the loop will execute and will no need to run again and again.


while secret_number != guess_number:
    if secret_number > guess_number:
        print("Too low! try again")


    else:
        print("Too high! try again")
    guess_number = int(input("Try again: "))

print("Congradulations! you won")

