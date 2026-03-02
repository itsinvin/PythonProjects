import random

print("Thomas Whalen")
'''
Dice Game:
For this problem, you are going to create a program to simulate a dice (6-sided) game with the following rules:
1. The user rolls three dice at once
2. If no dice match in value, the user's score increases by the sum of the dice.
    Example: Rolled 1, 3, 4; Score increases by 8
3. If only two dice match in value, the user's score increases by twice the sum of the dice.
    Example: Rolled 1, 1, 5; Score increases by 14
4. If all three dice match in value, the user's score increases by triple the sum of the dice.
    Example: Rolled 5, 5, 5; Score increases by 45
5. The game ends once the user has a score greater than 1000
Your program should simulate the game rules and output only the amount of roles taken to win and the winning score.
Note: A roll is considered rolling all three dice and not each one individually.
'''

random.seed = 2
'''SET SEED TO BE 2 FOR TESTING
SET SEED TO BE 12 FOR SUBMITTING'''

dieMatch0 = 0
dieMatch2 = 0
dieMatch3 = 0

playerScore = 0

gameEnd = False

def rollDie():

    global roll
    global dieTotal

    global die1
    global die2
    global die3

    global dieMatch0
    global dieMatch2
    global dieMatch3

    global playerScore

    roll = input("Roll? (Y/N): ")

    if roll == "Y":

        die1 = random.randint(1, 6)
        die2 = random.randint(1, 6)
        die3 = random.randint(1, 6)

        dieTotal = die1 + die2 + die3

        # Calculates if any die match
        if (die1 != die2) or (die2 != die3) or (die3 != die1):
            dieMatch0 = dieMatch0 + (die1 + die2 + die3) + 1
        else:
            if (die1 == die2) or (die2 == die3) or (die3 == die1):
                dieMatch2 = dieMatch2 + (die1 + die2 + die3) * 2
            else:
                if (die1 == die2 == die3):
                    dieMatch3 = dieMatch3 + (die1 + die2 + die3) * 3

        # DEBUG
        '''print()
        print(die1)
        print(die2)
        print(die3)
        print()
        print(dieMatch0)
        print(dieMatch2)
        print(dieMatch3)
        print()
        print(dieTotal)
        print()'''

        # Score Calculation
        print()
        addedScore = dieMatch0 + dieMatch2 + dieMatch3
        playerScore = playerScore + dieMatch0 + dieMatch2 + dieMatch3
        print("Rolled " + str(die1) + ", " + str(die2) + ", " + str(die3) + "; " + "Score increases by " + str(addedScore))
        print()

        # Resets all die
        die1 = 0
        die2 = 0
        die3 = 0
        dieMatch0 = 0
        dieMatch2 = 0
        dieMatch3 = 0
        dieTotal = 0

    else:
        # Game ends if input character is not "Y"
        exit()

    rollDie()

rollDie()

if playerScore > 1000:
    print("You win!")