import tkinter as tk
from tkinter import ttk
import re

def analyze_password(event=None):
    password = entry.get()

    rules = [
        (len(password) >= 12, "At least 12 characters"),
        (bool(re.search(r"[A-Z]", password)), "Uppercase letter"),
        (bool(re.search(r"[a-z]", password)), "Lowercase letter"),
        (bool(re.search(r"[0-9]", password)), "Number"),
        (bool(re.search(r"[^a-zA-Z0-9\s]", password)), "Special character")
    ]

    score = sum(condition for condition, message in rules)

    progress["value"] = score * 20

    if not password:
        strength = "Enter a password"
        color = "#94a3b8"
    elif score <= 2:
        strength = "Weak"
        color = "#ef4444"
    elif score <= 4:
        strength = "Medium"
        color = "#eab308"
    else:
        strength = "Strong"
        color = "#22c55e"

    result.config(
        text=f"Strength: {strength}",
        fg=color
    )

    feedback = []

    for condition, message in rules:
        if condition:
            feedback.append("[PASS] " + message)
        else:
            feedback.append("[FAIL] " + message)

    suggestions.config(text="\n".join(feedback))


def toggle_password():
    if entry.cget("show") == "*":
        entry.config(show="")
        show_button.config(text="Hide")
    else:
        entry.config(show="*")
        show_button.config(text="Show")


def clear_password():
    entry.delete(0, tk.END)
    analyze_password()
    entry.focus()


root = tk.Tk()
root.title("Password Strength Analyzer")
root.geometry("550x560")
root.configure(bg="#0f172a")
root.resizable(False, False)

tk.Label(
    root,
    text="PASSWORD STRENGTH",
    font=("Arial", 22, "bold"),
    bg="#0f172a",
    fg="#38bdf8"
).pack(pady=(30, 5))

tk.Label(
    root,
    text="Cyber Security Project",
    font=("Arial", 12),
    bg="#0f172a",
    fg="#94a3b8"
).pack(pady=5)

tk.Label(
    root,
    text="Enter your sample password",
    font=("Arial", 13),
    bg="#0f172a",
    fg="white"
).pack(pady=(20, 10))

frame = tk.Frame(root, bg="#0f172a")
frame.pack()

entry = tk.Entry(
    frame,
    font=("Arial", 16),
    width=25,
    show="*"
)
entry.pack(side=tk.LEFT, padx=5)

show_button = tk.Button(
    frame,
    text="Show",
    command=toggle_password
)
show_button.pack(side=tk.LEFT)

tk.Button(
    root,
    text="Analyze Password",
    command=analyze_password,
    bg="#38bdf8",
    fg="#0f172a",
    font=("Arial", 12, "bold"),
    width=20
).pack(pady=20)

progress = ttk.Progressbar(
    root,
    length=380,
    maximum=100
)
progress.pack(pady=5)

result = tk.Label(
    root,
    text="Strength: Enter a password",
    font=("Arial", 16, "bold"),
    bg="#0f172a",
    fg="white"
)
result.pack(pady=15)

suggestions = tk.Label(
    root,
    text="",
    font=("Arial", 12),
    bg="#0f172a",
    fg="#e2e8f0",
    justify=tk.LEFT
)
suggestions.pack(pady=5)

tk.Button(
    root,
    text="Clear Password",
    command=clear_password,
    bg="#334155",
    fg="white",
    width=18
).pack(pady=15)

tk.Label(
    root,
    text="Developed by Parkesh S",
    font=("Arial", 10),
    bg="#0f172a",
    fg="#94a3b8"
).pack(side=tk.BOTTOM, pady=15)

entry.bind("<KeyRelease>", analyze_password)
entry.focus()

analyze_password()
root.mainloop()