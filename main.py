from art import logo
from random import choice

# Welcome and Comp Choice
print(logo)
print("Welcome to the Number Guessing Game! \nI'm thinking of number between 1 and 100")
comp_choice = choice(range(0,100))


#Difficulty selection
not_difficulty_chosen = True
while not_difficulty_chosen:
    difficulty =  input("Choose a difficulty. Type 'easy' or 'hard':  ")
    if difficulty.upper() == "EASY":
        attempts = 10
        not_difficulty_chosen = False
    elif difficulty.upper() == "HARD":
        attempts = 5
        not_difficulty_chosen = False
    else:
        print("Invalid Input, choose again")



 #Function to compare the guess with comp_choice
def compare(guess,comp_choice):
    if guess < comp_choice:
        return "Too Low"
    else:
        return "Too High"




while attempts:
    guess = int(input("Make a guess:  "))
    if guess == comp_choice:
        print (" You guessed the correct number! You Won!")
        break
    else:
        print(compare(guess,comp_choice),"\nGuess Again.")
        attempts -=1
        print(f"You have {attempts} attempts remaining to guess the number.")



if attempts == 0:
    print(" You've run out of guesses, Refresh the page to run again.")

