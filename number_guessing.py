import random

print("Welcome to the Number Guessing Game!")
guess = random.randint(1, 100);
print("I'm tinking of a number between 1 and 100.")
print("Please selest the difficulty level:")
print("1. Easy (10 chances")
print("2. Medium (5 chances")
print("3. Hard (3 chances)")

    
while True:
    choice = int(input("Enter your choice: "))
    if(choice == 1):
        print("Great, you have selected the easy difficulty level.")
        print("Let's start the game!")
        chance = 10
        break;
        
    if (choice == 2):
        print("Great, you have selected the medium difficulty level.")
        print("Let's start the game!")
        chance = 5
        break;
        
    if (choice == 3):
        print("Great, you have selected the hard difficulty level.")
        print("Let's start the game!")
        chance = 3
        break;
        

attempt = 0

for i in range(0, chance):
    ans = int(input("Enter your guess: "))
    if (ans > guess):
        print("Incorrect! The number is less than ", ans)
        attempt += 1
    elif (ans < guess):
        print("Incorrect! The number is greater than ", ans)
        attempt += 1
    else:
        attempt += 1
        print("Congratulations! You guessed the correct number in ", attempt," attempts.")
        break
        
if(ans != guess):
    print("Game over, you've run out of guesses.")
        
        
        
        
        
        
        
        
        
        
        
        
        
        
        
        
        
        
        
        
