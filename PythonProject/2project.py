from tkinter import *
window = Tk()
photo = PhotoImage(file="logo.png")

label = Label(window,
              text="Hello World",
              font=("Arial",
              40, "bold"),
              fg="yellow",
              bg="gray",
              relief=RAISED,
              bd=10,
              padx=20,
              pady=20,
              image=photo,
              compound='top')
label.pack()
window.mainloop()
label.pack()
#label.place(x=100, y=100)



window.mainloop()