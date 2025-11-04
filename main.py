import random
from askii import rock,paper,scissors
aski = [rock,paper,scissors]
computerChoice=random.randint(0,2)
userChoice=int(input("What do you choose? Type 0 for Rock, 1 for Paper or 2 for Scissors. "))
if userChoice >= 3 or userChoice < 0:
    print("You typed an invalid number. You lose!")
else:
    print(f"You choose {aski[userChoice]} \nComputer choose {aski[computerChoice]}")
    if userChoice == computerChoice:
        print("Draw!")
    elif userChoice == 0 and computerChoice == 2:
        print("You win!")
    elif userChoice == 1 and computerChoice == 0:
        print("You win!")
    elif userChoice == 2 and computerChoice == 1:
        print("You win!")
    else:
        print("You lose!")





