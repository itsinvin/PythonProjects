import random

score = 0
cpuScore = 0
turnScore = 0
cpuTurnScore = 0
gameOn = True
yourTurn = True
cpuTurn = False

while gameOn == True:
    if yourTurn == True:
        print("What would you like to do?")
        print("Ex: Roll, Hold, Score, CPU Score")
        inp = input()
        print()

    if inp == "Roll":
        die = random.choice((1, 2, 3, 4, 5, 6))
        turnScore = turnScore + die
        if die == 1:
            turnScore = 0
            print("You rolled a 1! Turn over.")
            yourTurn = False
            CPUTurn = True
            inp = "Hold"
        else:
            print("You rolled a " + str(die) + "!")
            print("Your turn score is now " + str(turnScore))
            print("Your score is " + str(score))
            print()
            yourTurn = True

    if inp == "Hold":
        cpuTurn = True
        print("Your score is now " + str(score) + "!")
        print()

    if inp == "Hold" and turnScore != 0:
        score = score + turnScore

    while cpuTurn == True:
        print("CPU's Turn")
        cpuHold = random.randint(0,1)
        if cpuHold == 0:
            print("The CPU held! Turn over.")
            print("The CPU's score is now " + str(cpuScore))
            print()
            cpuTurn = False
            youTurn = True
            inp = "Roll"
            cpuScore = cpuScore + cpuTurnScore
        else:
            cpuDie = random.choice((1, 2, 3, 4, 5, 6))
            cpuTurnScore = cpuTurnScore + cpuDie
            if cpuDie == 1:
                cpuTurnScore = 0
                print("CPU rolled a 1! Turn over.")
                print()
                yourTurn = True
                cpuTurn = False

            else:
                cpuScore = cpuScore + cpuTurnScore
                print("The CPU rolled a " + str(cpuDie) + "!")
                print("The CPU's score is now " + str(turnScore))
                print("The CPU's turn score is now " + str(cpuTurnScore))
                print()

    if inp == "Score":
        print("Your score is currently " + str(score))
        print()
        yourTurn = True

    if inp == "CPU Score":
        print("The CPU's score is currently " + str(cpuScore))
        print()
        yourTurn = True

    if score == 100:
        print("You win! Game over.")
        gameOn = False

    if cpuScore == 100:
        print("CPU won! Game over.")
        gameOn = False