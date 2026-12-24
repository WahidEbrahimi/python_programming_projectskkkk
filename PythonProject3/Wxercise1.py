import tkinter as tk
root = tk.Tk()
title = tk.Label(
    root,
    text="Square Root",
    bg="white",
    fg="black",
)
root.geometry("300x300")
root.title("Square")
root.resizable(False, True)
label = tk.Label(root, text="Hello World")
name_label = tk.Label(root, text="what is your name")
name_input = tk.Entry(root)
label.pack()
root.mainloop()

