from tkinter import *

count = 0

def click():
    global count
    count+=1
    label.config(text=count)
    label2.pack()


window = Tk()
button = Button(window, text="click me!")
button.config(command=click)
button.config(font=("Verdana", 40, "bold"))
button.config(bg="#fffb1f")
button.config(fg="#ff6200")
button.config(activebackground="#ff6600")
button.config(activeforeground="#ff6600")
image = PhotoImage(file="logo.png")
button.config(image=image)
button.config(compound='bottom')
#button.config(state=DISABLED)

label = Label(window, text="0")
label.config(font=("Monospace", 40))
label.pack()
button.pack()
button.pack()
label2 = Label(window, image=image)
window.mainloop()