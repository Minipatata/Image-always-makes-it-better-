#Create a Tkinter Application which consists of a root window with a label and an image.
from PIL import Image,ImageTk
import tkinter as tk
window=tk.Tk()
window.title("Images in tkinter")
window.geometry("200x200")
image=Image.open("op1dti.png")
image=ImageTk.PhotoImage(image)
label=tk.Label(window,image=image)
label.pack()
window.mainloop()