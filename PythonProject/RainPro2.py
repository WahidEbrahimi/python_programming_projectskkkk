import tkinter as tk
import random

WIDTH = 700
HEIGHT = 450

root = tk.Tk()
root.title("Rainy Sky")
root.geometry(f"{WIDTH}x{HEIGHT}")
root.resizable(False, False)

canvas = tk.Canvas(
    root,
    width=WIDTH,
    height=HEIGHT,
    bg="#263b59",  # Cloudy blue-gray sky
    highlightthickness=0
)
canvas.pack()

raindrops = []

for _ in range(1800):
    x = random.randint(0, WIDTH)
    y = random.randint(0, HEIGHT)
    length = random.randint(10, 20)
    speed = random.randint(5, 12)

    drop = canvas.create_line(
        x, y, x - 3, y + length,
        fill="#a8d8ea",
        width=2
    )
    raindrops.append((drop, speed, length))

def move_rain():
    for drop, speed, length in raindrops:
        canvas.move(drop, -1, speed)
        x1, y1, x2, y2 = canvas.coords(drop)

        if y1 > HEIGHT:
            x = random.randint(0, WIDTH)
            canvas.coords(drop, x, -length, x - 3, 0)

    root.after(50, move_rain)

move_rain()
root.mainloop()