from tkinter import *
food = ["pizza", "barger", "hotdog"]
def order():
    if(x.get() == 0):
        print("you ordered the pizza")
    elif(x.get() == 1):
        print("you ordered the barger")
    elif(x.get() == 2):
        print("you ordered the hotdog")
    else:
        print("Huh?")
window = Tk()

x = IntVar()

for index in range(len(food)):
    radiobutton = Radiobutton(window,
                              text=food[index],
                              variable=x,
                              value=index,
                              padx=25,
                              font=("Arial", 40,),
                              width=20,
                              command=order
                              )
    radiobutton.pack(anchor="nw")
    radiobutton.pack()

window.mainloop()