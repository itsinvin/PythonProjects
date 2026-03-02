import random


words = list()

with open("words.txt") as f:
    for line in f:
        words.append(line.lower())
word = random.choice(words).strip()
print (word)

totalCorrect = 0
totalIncorrect = 0
letterCount=0
correctLetters=word[0:]

wordLength=len(word)
for letter in word:
    print("_", end="")
    letterCount+=1
    #actualLetter=(word[letter])

for letter in word:
    print(" ")
    letterGuess = (str(input("Guess 1 letter: ")))
    if letterGuess==correctLetters:
        totalCorrect+=1
        print (totalCorrect)






'''
Hangman Ascii art:


  -----
 /     \\
 |
 |
 |
---

  -----
 /     \\
 |     ( )
 |
 |
---

  -----
 /     \\
 |     ( )
 |      |
 | 
---

  -----
 /     \\
 |     ( )
 |     /|
 |      
---

  -----
 /     \\
 |     ( )
 |     /|\\
 |      
---

  -----
 /     \\
 |     ( )
 |     /|\\
 |     /
---


  -----
 /     \\
 |     ( )
 |     /|\\
 |     /\\
---
'''



'''
while letterCount<=wordLength:
    print(" ")
    letterGuess = (str(input("Guess 1 letter: ")))

    for letter in word:
        if letterGuess==str(word[0:wordLength]):
            totalCorrect+=1
    print (totalCorrect)
'''

