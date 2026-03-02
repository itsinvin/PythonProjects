import random

mean = 81.2
stanDev = 12.4

A = 0
B = 0
C = 0
D = 0
F = 0


for i in range(100):
    grade = random.normalvariate(mean, stanDev)
    
    if grade >= 90:
        A += 1
    elif grade >= 80:
        B += 1
    elif grade >= 70:
        C += 1
    elif grade >= 60:
        D += 1
    else:
        F += 1

print("A's: " + str(A))
print("B's: " + str(B))
print("C's: " + str(C))
print("D's: " + str(D))
print("F's: " + str(F))