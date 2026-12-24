import tkinter as tk
import random

root = tk.Tk()
root.title("RainPro")
root.geometry("500x500")
root.resizable(False,False)


canvas = tk.Canvas(root, bg="#172333", highlightthickness=0)
canvas.pack(fill="both", expand=True)

raindrops = []

# Create 50 raindrops at different positions
for _ in range(500):
    x = random.randint(0, 400)
    y = random.randint(0, 300)
    drop = canvas.create_line(x, y, x, y + 15, fill="#8ecae6", width=2)
    speed = random.randint(4, 10)
    raindrops.append((drop, speed))

def move_rain():
    for drop, speed in raindrops:
        canvas.move(drop, 0, speed)

        # Put the drop back at the top after it falls off the canvas
        x1, y1, x2, y2 = canvas.coords(drop)
        if y1 > 300:
            x = random.randint(0, 400)
            canvas.coords(drop, x, -15, x, 0)

    root.after(50, move_rain)

move_rain()
root.mainloop()