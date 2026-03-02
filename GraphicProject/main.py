from tkinter import *
from tkinter.font import *
from PIL import Image
import requests
from io import BytesIO
import os

def click(event):
    # print("(" + str(event.x) + ", " + str(event.y) + "), ", end="")
    if event.x >= 25:
        if event.x <= 275:
            if event.y >= 400:
                if event.y <= 500:
                    print("Blue button pressed!")
    if event.x >= 325:
        if event.x <= 575:
            if event.y >= 400:
                if event.y <= 500:
                    print("Red button pressed!")

win = Tk()
win.title("Project!")

c=Canvas(win, width=600, height=800)

newFont = Font(family="FreeSans", size=30, weight=BOLD)
c.create_text((300, 225),font=newFont, text="Which one is Red?", fill="Black")

c.create_rectangle((25, 400), (275, 500),fill="Blue")
c.create_rectangle((325, 400), (575, 500),fill="Red")

c.bind("<Button-1>", click)
c.pack()
win.mainloop()