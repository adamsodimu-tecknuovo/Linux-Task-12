# This brings Python's random module. This is for the computer to randomly choose a weapon to play rock, paper scissors.

import random

# This while loop will keep the game running with the winning conditions decided below.
# This keeps the game running forever until you manually stop it

while True:


    # This asks the user to type something.
    # What they type is stored in the response variable

    response = input("Choose rock, paper or scissors: ").upper().lower()


    # This is a list of the possible choices the computer will randomly choose.

    weapons = ['rock', 'paper', 'scissors']

    # random.choice(weapons) picks one of the items from the list.
    # This result is stored in the computer_guess variable

    computer_guess = random.choice(weapons)

   # This prints what the computer selected

    print("Computer chose: " + computer_guess)

    

    # These if statements are the games logic.
    # This is where we compare the player's choice against the computer's choice.




    # Draw condition

    if response == computer_guess:
        print("It's a draw!")

        response = input("Do you want to play again? yes/no: ")
        if response == "no":
            print("Goodbye! ")
            break
        else:
            continue



    # Rock beats scissors condition

    elif response == "rock" and computer_guess == "scissors":
        print("rock beats scissors! ")
        print("You win! ")
        response = input("Do you want to play again? yes/no: ")
        if response == "no":
            print("Goodbye! ")
            break
        else:
            continue


    

        # Rock beats paper condition


    elif response == "rock" and computer_guess == "paper":
        print("You lose! ")
        response = input("Do you want to play again? yes/no: ")
        if response == "no":
            print("Goodbye! ")
            break
        else:
            continue



        # Scissors beats paper condition

    
    elif response == "scissors" and computer_guess == "paper":
        print("You win! ")
        response = input("Do you want to play again? yes/no: ")
        if response == "no":
            print("Goodbye! ")
            break
        else:
            continue


            # Scissors beats rock condition

    elif response == "scissors" and computer_guess == "rock":
        print("You lose! ")
        response = input("Do you want to play again? yes/no: ")
        if response == "no":
            print("Goodbye! ")
            break
        else:
            continue



        # Paper beats rock condition

    elif response == "paper" and computer_guess == "rock":
        print("You win! ")
        response = input("Do you want to play again? yes/no: ")
        if response == "no":
            print("Goodbye! ")
            break
        else:
            continue



        # Paper beats scissors condition

    elif response == "paper" and computer_guess == "scissors":
        print("You lose! ")
        response = input("Do you want to play again? yes/no: ")
        if response == "no":
            print("Goodbye! ")
            break
        else:
            continue


        # This checks if the inputs a valid character. Spelling mistakes and anything not in the wepaons list will print this error message.
    else:
        if response not in weapons:
            print("Invalid input. Please choose the correct weapon: ")
        

   


        

        



    


    

        




    


    








    


    



        

    