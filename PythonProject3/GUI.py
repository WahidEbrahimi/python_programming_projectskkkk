import tkinter as tk
import pyttsx3

root = tk.Tk()
label = tk.Label(
    root,
    text="Advanced Programming",
    font=("B Nazanin", 12, "bold"),
)

title = tk.Label(
    root,
    text="Advnced Programming",
    font=("B Nazanin", 12, "bold")
)

subtitle = tk.Label(
    root,
    text="Student in Class",
    font=("B Nazanin", 12, "bold")
)

tk.Label(root, text="Waiting...")
label.config(text="Operation Completed!")
label["text"] = "updated"

label.pack()

def say_hello():
    print("Hello from tkinter")
button = tk.Button(
    root,
    text="Button clicked",
    command=say_hello,
)
button.pack()

name_entry = tk.Entry(
    root,
    width=30
)
name_entry.pack()
name = name_entry.get()

root.title("Student in Kabul University")
root.geometry("500x300")
root.geometry("500x300+100+50")
root.minsize(300, 300)
root.resizable(True, True)
root.mainloop()