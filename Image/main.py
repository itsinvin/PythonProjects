from tkinter import *
from PIL import Image
import requests
from io import BytesIO
import os

'''
name - The file name to store your image under
url - The image address of an image
width - (Optional) A pixel size to resize your image width to
height - (Optional) A pixel size to resize your image height to

Returns the location of your stored image
'''

def makeImage(name, url, width=0, height=0):
    response = requests.get(url)
    img = Image.open(BytesIO(response.content))
    if width <= 0:
        width = img.size[0]
    if height <= 0:
        height = img.size[1]
    img = img.resize((width, height))
    dir_path = os.path.dirname(os.path.realpath(__file__))
    if not os.path.isdir(dir_path+'\\Images\\'):
        os.mkdir(dir_path+'\\Images\\')
    file_path = dir_path+'\\Images\\'+name
    img.save(file_path, "GIF")
    return PhotoImage(file=file_path)

win = Tk()
win.title("Images")

c=Canvas(win, width=500, height=500, bg="Green")

puppy=makeImage("puppy", "https://encrypted-tbn0.gstatic.com/images?q=tbn:ANd9GcSJfxruGOfqEAjxoln8oSDjlDxv96SM7RC0nA&s", 500, 500)
c.create_image(250, 250, image=puppy)

c.pack()
win.mainloop()