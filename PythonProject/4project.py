from tkinter import *

def submit():
    username = entry.get()
    print("Hello "+username)

def delete():
    entry.delete(0, END)

def backspace():
    entry.delete(len(entry.get()) - 1, END)

window = Tk()

submit = Button(window,text="submit",command=submit)
submit.pack(side="right")

delete = Button(window,text="delete",command=delete)
delete.pack(side="right")

backspace = Button(window,text="backspace",command=backspace)
backspace.pack(side="right")

entry = Entry()
entry.config(font=("Ink Free", 50))
entry.config(bg="gray")
entry.config(fg="yellow")
#entry.insert(0,"pizza")
#entry.config(state=DISABLED)
entry.config(width=10)
#entry.config(show="%")
entry.pack()
window.mainloop()