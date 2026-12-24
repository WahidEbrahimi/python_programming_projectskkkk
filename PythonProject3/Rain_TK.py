import tkinter as tk
import random
WIGTH = 500
HEIGHT = 700
NUMBER_OF_DROPS = 4000
window = tk.Tk()
window.title("Rain")
canvas = tk.Canvas(window, height=HEIGHT, width=WIGTH, bg="#102a43",highlightthickness=0)
canvas.pack()
drops = []
for i in range(NUMBER_OF_DROPS):
    x = random.randint(0, WIGTH)
    y = random.randint(0, WIGTH)
    length = random.randint(10, 20)
    drop = canvas.create_rectangle(x, y, x-3, y+length, fill="#203b54", width=2)
    drops.append((drop, length))
def rain():
    for drop, length in drops:
        canvas.move(drop, 3, 25)
        x1, y1, x2, y2 = canvas.coords(drop)
        if y1 > HEIGHT:
            new_x = random.randint(0, WIGTH)
            canvas.coords(drop, new_x, -length, new_x - 3, 0)
        window.after(30, rain)
rain()
window.mainloop()


