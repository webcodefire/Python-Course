import tkinter as tk

# Create main window
root = tk.Tk()
root.title("Simple Calculator")
root.geometry("320x420")
root.resizable(False, False)
root.configure(bg="#222")

# Global expression variable
expression = ""

# Functions
def press(num):
    global expression
    expression += str(num)
    equation.set(expression)

def clear():
    global expression
    expression = ""
    equation.set("")

def equal():
    global expression
    try:
        total = str(eval(expression))
        equation.set(total)
        expression = total
    except Exception:
        equation.set("Error")
        expression = ""

# Entry field
equation = tk.StringVar()
entry = tk.Entry(root, textvariable=equation, font=("Arial", 20), bd=10, insertwidth=2, width=14, borderwidth=4, relief="ridge", justify="right", bg="#333", fg="white")
entry.grid(row=0, column=0, columnspan=4, pady=5, padx=5)

# Button layout
buttons = [
    ("7", 1, 0), ("8", 1, 1), ("9", 1, 2), ("/", 1, 3),
    ("4", 2, 0), ("5", 2, 1), ("6", 2, 2), ("*", 2, 3),
    ("1", 3, 0), ("2", 3, 1), ("3", 3, 2), ("-", 3, 3),
    ("0", 4, 0), (".", 4, 1), ("=", 4, 2), ("+", 4, 3),
]

for (text, row, col) in buttons:
    if text == "=":
        tk.Button(root, text=text, padx=20, pady=20, font=("Arial", 18, "bold"), bg="#09f", fg="white",
                  command=equal).grid(row=row, column=col, padx=5, pady=5)
    else:
        tk.Button(root, text=text, padx=20, pady=20, font=("Arial", 18, "bold"), bg="#444", fg="white",
                  command=lambda t=text: press(t)).grid(row=row, column=col, padx=5, pady=5)

# Clear button
tk.Button(root, text="C", padx=20, pady=20, font=("Arial", 18, "bold"), bg="#f33", fg="white",
          command=clear).grid(row=5, column=0, columnspan=4, sticky="we", padx=10, pady=10)

root.mainloop()
