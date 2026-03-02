ofAge=float(input("Enter your age: "))
if ofAge>=16:
    print("You are of age!")
else:
    print("You are not of age!")

print()

graduation=str(input("Have you graduated high school? (Yes/No): "))
if graduation=="Yes":
    print("Graduated")
else:
    print("Not Graduated")

if graduation=="Yes" and ofAge<=16:
    print()
    print("You are hired!")
else:
    print()
    print("You are not hired!")