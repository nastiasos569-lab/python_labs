import tkinter as tk


def press(symbol):
    current = display_var.get()
    if current == "0" and symbol not in (".", ")"):
        display_var.set(str(symbol))
    else:
        display_var.set(current + str(symbol))


def clear():
    display_var.set("0")


def calculate():
    expr = display_var.get()
    try:
        allowed = set("0123456789+-*/(). ")
        if not set(expr).issubset(allowed):
            raise ValueError("Invalid characters")
        result = eval(expr, {"__builtins__": None}, {})
        display_var.set(str(result))
    except ZeroDivisionError:
        display_var.set("Ділення на 0")
    except Exception:
        display_var.set("Помилка")


window = tk.Tk()
window.title("Calculator")
window.resizable(False, False)

display_var = tk.StringVar(value="0")
entry = tk.Entry(
    window,
    textvariable=display_var,
    font=("Arial", 14),
    justify="right",
    bd=5,
    relief=tk.SUNKEN,
    width=18,
)
entry.grid(row=0, column=0, columnspan=4, padx=6, pady=6, ipady=4)

buttons = [
    ("1", 1, 0), ("2", 1, 1), ("3", 1, 2), ("+", 1, 3),
    ("4", 2, 0), ("5", 2, 1), ("6", 2, 2), ("-", 2, 3),
    ("7", 3, 0), ("8", 3, 1), ("9", 3, 2), ("*", 3, 3),
    ("0", 4, 0), ("(", 4, 1), (")", 4, 2), ("/", 4, 3),
]

for text, r, c in buttons:
    tk.Button(
        window,
        text=text,
        font=("Arial", 12),
        width=4,
        height=2,
        command=lambda ch=text: press(ch),
    ).grid(row=r, column=c, padx=3, pady=3)

tk.Button(
    window,
    text="=",
    font=("Arial", 12),
    width=9,
    height=2,
    command=calculate,
).grid(row=5, column=0, columnspan=2, padx=3, pady=4, sticky="we")

tk.Button(
    window,
    text="Clear",
    font=("Arial", 12),
    width=9,
    height=2,
    command=clear,
).grid(row=5, column=2, columnspan=2, padx=3, pady=4, sticky="we")

window.mainloop()