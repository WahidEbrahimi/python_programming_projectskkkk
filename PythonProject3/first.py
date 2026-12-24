import tkinter as tk

def say_hello():
    label.config(text="Button clicked!")

window = tk.Tk()
window.title("Advaced Programming")
label = tk.Label(window, text="Hello World!")
label.pack()
window.geometry("900x800")

label = tk.Label(window, text="Python Programming", font=("Arial", 25, "bold"))
label.pack()
label.pack()
label.pack()
button = tk.Button(window, text="Click Me")
label.pack(pady=20)

subtitle = tk.Label(

)

Button = tk.Button(window, text="Click Me", command=say_hello)
button.pack()

window.mainloop()