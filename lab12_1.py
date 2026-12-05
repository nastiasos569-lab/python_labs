import tkinter as tk


def show_name():
    name = entry.get().strip()
    if name:
        lbl_result.config(text=f"Ваше ім'я - {name}")
    else:
        lbl_result.config(text="Введіть ім'я!")


window = tk.Tk()
window.title("Name")
window.geometry("260x140")

lbl_prompt = tk.Label(window, text="Введіть ім'я")
lbl_prompt.pack(pady=(10, 2))

entry = tk.Entry(window)
entry.pack(pady=4)
entry.focus()

btn_ok = tk.Button(window, text="OK", command=show_name)
btn_ok.pack(pady=4)

lbl_result = tk.Label(window, text="Ваше ім'я - ___________")
lbl_result.pack(pady=(4, 10))

window.mainloop()