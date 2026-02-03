from tkinter.filedialog import *
from tkinter import *
import tkinter as tk
from tkinter.filedialog import asksaveasfile


def saveFile():
    new_file=asksaveasfile(mode='w',filetypes=[("Text File","*.txt")])
    if new_file is None:
        return
    text=str(entry.get(1.0,END))
    new_file.write(text)
    new_file.close()
def clearFile():
    entry.delete("1.0",END)
def openFile():
    file=askopenfile(mode="r",filetypes=[("Text File","*.txt")])
    if file is  None:
        return

    content=file.read()
    entry.delete("1.0",END)
    entry.insert(INSERT,content)
    file.close()

canvas=tk.Tk()
canvas.geometry("600x600")
canvas.title("Notepad")
canvas.configure(bg="white")
top=Frame(canvas)
top.pack(padx=10,pady=10,anchor="nw")

button1=Button(canvas,text="Open",bg="White",command=openFile)
button1.pack(in_=top,side=LEFT)

button2=Button(canvas,text="Save",bg="White",command=saveFile)
button2.pack(in_=top,side=LEFT)

button3=Button(canvas,text="Clear",bg="White",command=clearFile)
button3.pack(in_=top,side=LEFT)

button4=Button(canvas,text="Exit",bg="White",command=exit)
button4.pack(in_=top,side=LEFT)

entry=Text(canvas,wrap=WORD,bg='#F9DDA4',font=("Arial",12))
entry.pack(padx=10,pady=5,expand=TRUE,fill=BOTH)

canvas.mainloop()
