from tkinter import *

def submit():
    print(ent.get())

win = Tk()
win.title("Entry")

c = Canvas(win, width=500, height=500)
ent = Entry(win)
but = Button(win, text="Submit", command=submit)

c.pack()
ent.pack()
but.pack()
win.mainloop()