from tkinter import *
import math

print("Thomas Whalen")

'''
Shapes:
Create a program that asks the user to enter a length. Output the following information based on that length, rounded to
3 decimals:
Perimeter of square with side length of input
Area of square with side length of input
Circumference of circle with radius of input
Area of circle with radius of input
Surface area of cube with side length of input
Volume of cube with side length of input
Surface area of sphere with radius of input
Volume of sphere with radius of input
'''

num = input("Enter a number: ")

print("Perimeter of Square: ")

squPer = round(float(num) * 4, 3)
print(squPer)

print("Area of Square: ")

squArea = round(float(num) * float(num), 3)
print(squArea)

print("Circumference of Circle: ")

cirCirc = round(2 * float(num) * math.pi, 3)
print(cirCirc)

print("Area of Circle: ")

cirArea = round((float(num) ** 2) * math.pi, 3)
print(cirArea)

print("Surface Area of Cube: ")

cubeSurf = round((float(num) ** 2) * 6, 3)
print(cubeSurf)

print("Volume of Cube: ")

cubeVol = round(float(num) ** 3, 3)
print(cubeVol)

print("Surface Area of Sphere: ")

sphSurf = round(float(num) ** 2 * math.pi * 4, 3)
print(sphSurf)

print("Volume of Sphere: ")

sphVol = round(float(num) ** 3 * (4/3) * math.pi, 3)
print(sphVol)