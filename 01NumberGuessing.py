import random

while True:
    print(f"Insert range min:max")
    while True:
        try:
            minr=int(input("min:"))
            break
        except:
            print("The minimum must be an integer that is higher than 0.")
            continue

    while True:
        try:
            maxr=int(input("max:"))
            if maxr>minr:
                break
            else:
                print(f"The maximum must be an integer that is higher than {minr}.")
                continue
        except:
            print(f"The maximum must be an integer that is higher than {minr}")
            continue

        
    print(f"The computer is thinking of a number between {minr}:{maxr}.")
    number = random.randint(minr,maxr)

    while True:
        try:
            guesses=int(input("How many guesses would you like to have? "))
            if guesses>0:
                break
            else:
                print(f"The guess must be an integer that is higher than 0.")

        except:
            print(f"The guess must be an integer that is between {minr} and {maxr}")
            continue
    print("--------------------------------------------------------------------------")
    print("Computer has thought of a number. Try to guess it!")
    print(f"You have {guesses} guesses.")
    print("--------------------------------------------------------------------------")


    while guesses>0:
        while True:
            try:
                pGuess=int(input("Your guess is..?  "))
                if pGuess > maxr or pGuess < minr:
                    print("Guess out of range.")
                else:
                    break
            except:
                print(f"Your guess must be an integer between {minr} and {maxr}")
                continue

        if pGuess == number:
            print("You have guessed correctly!")
            break
        else:
            guesses = guesses-1
            if pGuess>number:
                print(f"Your guess '{pGuess}' is BIGGER than the number the computer has in mind.")
                print("---")
            elif pGuess<number:
                print(f"Your guess '{pGuess}' is SMALLER than the number the computer has in mind.")
                print("---")
        
            if guesses == 0:
                print("You are out of guesses.")
                print(f"The computer's guess was {number}")
                break
        print(f"You have {guesses} guesses left.")

    while True:
        choice = input("Would you like to play again? Y/N ")
        choice = choice.lower()

        if choice in  ["n","no","nope","nah"]:
            exit()
        elif choice in ["yes","y","yea","yeah","yah","yup","ya"]:
            print("----------New Game---------------")
            break
        else:
            choice = input("Invalid input. Would you like to play again? Y/N ")