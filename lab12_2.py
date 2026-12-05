import tkinter as tk


def convert():
    try:
        amount = float(entry_amount.get().replace(",", "."))
        rate = float(entry_rate.get().replace(",", "."))
        result = amount * rate
        lbl_result.config(text=f"{result:.2f} грн")
    except ValueError:
        lbl_result.config(text="Помилка вводу")


def update_rate(*_):
    if currency_var.get() == "USD":
        entry_rate.delete(0, tk.END)
        entry_rate.insert(0, "41.50")
    else:
        entry_rate.delete(0, tk.END)
        entry_rate.insert(0, "45.00")


root = tk.Tk()
root.title("Конвертер")
root.geometry("280x160")

currency_var = tk.StringVar(value="USD")
currency_var.trace_add("write", update_rate)

tk.Label(root, text="Виберіть валюту").grid(row=0, column=0, sticky="w", padx=8, pady=4)
tk.Radiobutton(root, text="долар", variable=currency_var, value="USD").grid(row=0, column=1, sticky="w")
tk.Radiobutton(root, text="євро", variable=currency_var, value="EUR").grid(row=1, column=1, sticky="w")

tk.Label(root, text="Курс").grid(row=2, column=0, sticky="w", padx=8, pady=2)
entry_rate = tk.Entry(root, width=12)
entry_rate.grid(row=2, column=1, sticky="w", pady=2)
entry_rate.insert(0, "41.50")

tk.Label(root, text="Введіть суму").grid(row=3, column=0, sticky="w", padx=8, pady=2)
entry_amount = tk.Entry(root, width=12)
entry_amount.grid(row=3, column=1, sticky="w", pady=2)

btn_convert = tk.Button(root, text="Конвертувати", command=convert)
btn_convert.grid(row=4, column=0, padx=8, pady=8, sticky="w")

lbl_result = tk.Label(root, text="0.00 грн", font=("Arial", 10, "bold"))
lbl_result.grid(row=4, column=1, sticky="w", padx=4)

root.mainloop()