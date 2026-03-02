import random

# PROBLEM 1
print("            .----.")
print(".---------. | == |")
print("|.-\"\"\"\"\"-.| |----|")
print("||       || | == |")
print("||       || |----|")
print("|'-.....-'| |::::|")
print("`\"\")---(\"\"` |___.|")
print(" /:::::::::::\" _ \"")
print("/:::=======:::\`\`|")
print("`\"\"\"\"\"\"\"\"\"\"\"\"\"`  '-'")

print()
print()

# PROBLEM 2
coin1 = random.randint(1, 2)
coin2 = random.randint(1, 2)

if coin1 == 1:
    heads1 = True
    tails1 = False
    result1 = "heads"
else:
    tails1 = True
    heads1 = False
    result1 = "tails"

if coin2 == 1:
    heads2 = True
    tails2 = False
    result2 = "heads"
else:
    tails2 = True
    heads2 = False
    result2 = "tails"

print("You flipped a " + result1 + " and a " + result2 + "!" )

if heads1 == True:
    if heads2 == True:
        print("You won!")

if tails1 == True:
    if tails2 == True:
        print("You won!")