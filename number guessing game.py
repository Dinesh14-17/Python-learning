import random
Guessing_No = random.randint(1,50)
while True:
    Guess= int(input("Enter the No between 1,50: "))
    if Guess == Guessing_No:
        print("congrats you guessed it Right")
        break
    elif Guess > Guessing_No:
        print("Too high Try again")    
    else:
        print("Too low Try again")    