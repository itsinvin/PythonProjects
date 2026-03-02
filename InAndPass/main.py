password = input("Enter a password: ")

chars = 0

for char in password:
    chars + 1

reason = ""
if chars <= 8:
    reason = "more than 8 characters."
else:
    reason = "nothing. Valid password."

if password:
    pass

print("You are missing " + reason)