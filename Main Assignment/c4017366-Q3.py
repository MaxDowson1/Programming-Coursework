import random

def generate_number():
    """
    Generate and return a random integer between 1 and 100
    This number becomes the hidden number the user must guess
    """
    return random.randint(1, 100)


def get_guess(attempt):
    """
    Ask the user for a guess and return it as an integer
    
    Parameter:
        attempt (int): The current guess number (1 to 5)
    """
    while True:
        try:
            guess = int(input("Guess " + str(attempt) + ": "))

            if guess < 1 or guess > 100:
                print("Please enter a number between 1 and 100")
            else:
                return guess

        except ValueError:
            print("Please enter a valid whole number")


def play_game():
    """
    Run the number guessing game

    The game:
     Chooses a random number from 1 to 100
     Allows the user 5 guesses
     After each guess, tells the user if it is too high or too low
     Ends early if the user guesses correctly
     Displays a loss message after 5 wrong guesses
    """
    
    Randnum = generate_number()
    print("I am thinking of a number between 1 and 100")
    print("You have 5 guesses")

    for attempt in range(1, 6):
        guess = get_guess(attempt)

        if guess == Randnum:
            print("Correct, You win!")
            break

        if guess < Randnum:
            print("Too low")
        else:
            print("Too high")

    else:
        print("Sorry, you lose. The number was", Randnum)


# Start the game
play_game()
