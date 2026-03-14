
import string
import secrets
import tkinter as tk
from tkinter import messagebox

def generate_password():
    try:
        length = int(length_var.get())
        if length < 8:
            messagebox.showerror("Error", "Minimum length is 8")
            return
    except ValueError:
        messagebox.showerror("Error", "Enter valid number")
        return

    chars = ""
    if letters_var.get():
        chars += string.ascii_letters
    if numbers_var.get():
        chars += string.digits
    if symbols_var.get():
        chars += string.punctuation

    if not chars:
        messagebox.showerror("Error", "Select at least one option")
        return

    # Strong password enforcement
    password = []
    if letters_var.get():
        password.append(secrets.choice(string.ascii_uppercase))
        password.append(secrets.choice(string.ascii_lowercase))
    if numbers_var.get():
        password.append(secrets.choice(string.digits))
    if symbols_var.get():
        password.append(secrets.choice(string.punctuation))

    while len(password) < length:
        password.append(secrets.choice(chars))

    secrets.SystemRandom().shuffle(password)

    result_var.set("".join(password))


def copy_password():
    root.clipboard_clear()
    root.clipboard_append(result_var.get())
    messagebox.showinfo("Copied", "Password copied!")

# GUI Setup
root = tk.Tk()
root.title("Secure Password Generator")
root.geometry("400x300")

length_var = tk.StringVar(value="12")
result_var = tk.StringVar()

letters_var = tk.BooleanVar(value=True)
numbers_var = tk.BooleanVar(value=True)
symbols_var = tk.BooleanVar(value=True)

tk.Label(root, text="Password Length").pack()
tk.Entry(root, textvariable=length_var).pack()

tk.Checkbutton(root, text="Letters", variable=letters_var).pack()
tk.Checkbutton(root, text="Numbers", variable=numbers_var).pack()
tk.Checkbutton(root, text="Symbols", variable=symbols_var).pack()

tk.Button(root, text="Generate", command=generate_password).pack(pady=5)
tk.Entry(root, textvariable=result_var, width=30).pack(pady=5)
tk.Button(root, text="Copy", command=copy_password).pack()

root.mainloop()
