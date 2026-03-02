# Problem 1
userInp = input("Enter a word: ")
for lines in userInp:
    print(lines)
    
# Problem 2
phrase = input("Enter a phrase: ")
for char in phrase:
    if char != " ":
        print(char)

# Problem 3
intInp = int(input("Enter a number: "))
for a in (range(1, intInp) + ". _____"):
    print(a)