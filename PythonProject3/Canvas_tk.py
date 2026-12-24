import tkinter as tk
window = tk.Tk()
window.title("Drawing")
window.geometry("600x400")
canvas = tk.Canvas(
    window,
    height=500,
    width=500,
    bg="white",
)
canvas.pack()

def draw(event):
    x = event.x
    y = event.y

    canvas.create_rectangle(
        event.x - 3,
        event.y - 3,
        event.x + 2,
        event.y + 2,
        fill="black"
    )

    canvas.bind("<B1-Motion>", draw)
    window.mainloop()

"""window = tk.Tk()
window.title("Drawing")
window.geometry("500x500")

window.mainloop()  """