from tkinter import *

def submit(event):
    c.create_rectangle((0, 0), (500, 500), fill="LemonChiffon")
    c.create_text((250, 250), text=ent.get(), fill="Black")

win = Tk()
win.title("Keyboard Interaction")

c = Canvas(win, width=500, height=500, bg="LemonChiffon")
ent=Entry(win)
win.bind("<Return>",submit)

c.pack()
ent.pack()
win.mainloop()