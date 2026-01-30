import random
import os

#List of words
easy_words = [
"cat","dog","sun","moon","book","tree","fish","milk","cake","ball",
"bird","rain","star","ship","frog","duck","fire","snow","road","hat",
"pen","cup","bed","door","sock","shoe","grass","leaf","ring","coin"
]

medium_words = [
"python","coding","banana","orange","planet","guitar","window","flower",
"castle","rocket","silver","dragon","school","bridge","forest","island",
"camera","pencil","butter","cheese","garden","animal","winter","summer",
"coffee","pizza","bottle","pillow","ladder","mirror"
]

hard_words = [
"astronaut","microscope","electricity","programming","artificial",
"mechanical","university","architecture","biological","encyclopedia",
"revolution","transportation","communication","international",
"environmental","psychology","mathematics","cryptography",
"neuroscience","sustainability","extraordinary","imagination",
"civilization","investigation","technology"
]

expert_words = [
"hippopotomonstrosesquipedaliophobia",
"antidisestablishmentarianism",
"floccinaucinihilipilification",
"pneumonoultramicroscopicsilicovolcanoconiosis",
"supercalifragilisticexpialidocious"
]

#Stages of the man being hung
def hangmanStage(wrong,guessedWord):
    print("|-----------")
    print("|       |   ")
    if wrong==0:
        print("|           ")
        print("|           ")
        print("|           ")
    elif wrong==1:
        print("|       O   ")
        print("|           ")
        print("|           ")
    elif wrong==2:
        print("|       O   ")
        print("|       |   ")
        print("|           ")
    elif wrong==3:
        print("|       O   ")
        print("|      /|   ")
        print("|           ")
    elif wrong==4:
        print("|       O   ")
        print("|      /|\\  ")
        print("|           ")
    elif wrong==5:
        print("|       O   ")
        print("|      /|\\  ")
        print("|      /    ")
    elif wrong==6:
        print("|       O   ")
        print("|      /|\\  ")
        print("|      /\\   ")
    print("|           ",  "   ", " ".join(guessedWord))

while True:

    wrong = 0

    print("____________________________________________________________________________________")
    print("Welcome to The Hangman!")
    print("To start, choose the word length:")
    print("1: Short")
    print("2: Medium")
    print("3: Long")
    print("4: Extra Long")
    print("5: Random")
    print("____________________________________________________________________________________")

    try:
        hLevel = int(input("Input the number corresponding to the hardness level you want:  "))
    except:
        print("Invalid input. Enter a number 1–5.")
        continue

    print("____________________________________________________________________________________")
    if hLevel<6 and hLevel>0:    
        if hLevel==1:
            word = random.choice(easy_words) #randomly picks a word from the desired list
            print("The hardness level: Easy")
            gameMode = "Short"
        elif hLevel==2:
            word = random.choice(medium_words)
            print("The hardness level: Medium")
            gameMode = "Medium"
        elif hLevel==3:
            word = random.choice(hard_words)
            print("The hardness level: Hard")
            gameMode = "Long"
        elif hLevel==4:
            word = random.choice(expert_words)
            print("The hardness level: Expert")
            gameMode = "Extra Long"
        elif hLevel==5:
            random_words = easy_words + medium_words + hard_words + expert_words
            word = random.choice(random_words)
            print("The hardness level: Random")
            gameMode = "Random"
        os.system("cls" if os.name == "nt" else "clear") #clears the terminal before start

    else:
        print("Wrong input, please input 1, 2, 3, 4 or 5.")
        continue

    guessedWord = ["_"] * len(word)

    print(gameMode)
    print("|-----------")
    print("|       |   ")
    print("|           ")
    print("|           ")
    print("|           ",  "   ", " ".join(guessedWord))

    guessedLetters = []

    while wrong < 6:

        print("The letters you have guessed:  ", guessedLetters)
        print("Lives left:  ", 6-wrong, "/ 6")
        letterGuess = input("Please input the letter you want to guess:  ").lower()

        if len(letterGuess) !=1 or not letterGuess.isalpha():   #to make sure the input is only 1 chaeacter an is a letter 
            print("Enter ONE letter only.")    
            continue
    
        letterFound = False
        
        if letterGuess in guessedLetters:
            print("You have already guessed this letter. Try again")
            continue

        guessedLetters.append(letterGuess)


        for i in range(len(word)):
            if letterGuess == word[i]: 
                letterFound = True
                guessedWord[i] = letterGuess

        if not letterFound:
            wrong = wrong + 1
        
        os.system("cls" if os.name == "nt" else "clear") #cleans terminal every round

        print(gameMode)
        hangmanStage(wrong,guessedWord)

        print("____________________________________________________________________________________")

        if "_" not in guessedWord:
            print("____________________________________________________________________________________")
            print("                            !!!YOU WIN!!!")
            print("You saved the man!")
            choice = input("Would you like to play again? Y/N ")
            choice = choice.lower()

            if choice in  ["n","no","nope","nah"]:
                exit()
            elif choice in ["yes","y","yea","yeah","yah","yup","ya"]:
                print("----------New Game---------------")
                break
            else:
                choice = input("Invalid input. Would you like to play again? Y/N ")
        
    if wrong==6:
        print("____________________________________________________________________________________")
        print("                            !!!YOU LOSE!!!")
        print("The man died...")
        print("The word was:  ", word)
        choice = input("Would you like to play again? Y/N ")
        choice = choice.lower()

        if choice in  ["n","no","nope","nah"]:
            exit()
        elif choice in ["yes","y","yea","yeah","yah","yup","ya"]:
            print("----------New Game---------------")
            break
        else:
            choice = input("Invalid input. Would you like to play again? Y/N ")
