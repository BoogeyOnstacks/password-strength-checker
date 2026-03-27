import re
import tkinter as tk

def check_strength(password):
    strength = 0

    if len(password) >= 8:
        strength += 1
    if re.search("[a-z]", password):
        strength += 1
    if re.search("[A-Z]", password):
        strength += 1
    if re.search("[0-9]", password):
        strength += 1
    if re.search("[@#$%^&+=]", password):
        strength += 1

    if strength <= 2:
        return "Weak ❌"
    elif strength <= 4:
        return "Moderate ⚠️"
    else:
        return "Strong ✅"

def evaluate():
    password = entry.get()
    result = check_strength(password)
    result_label.config(text=f"Strength: {result}")

# GUI setup
root = tk.Tk()
root.title("Password Strength Checker 🔐")
root.geometry("400x250")

label = tk.Label(root, text="Enter Password:")
label.pack(pady=10)

entry = tk.Entry(root, width=30, show="*")
entry.pack()

check_button = tk.Button(root, text="Check Strength", command=evaluate)
check_button.pack(pady=10)

result_label = tk.Label(root, text="Strength: ")
result_label.pack(pady=10)

root.mainloop()