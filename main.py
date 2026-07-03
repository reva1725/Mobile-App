import tkinter as tk
from tkinter import messagebox
import subprocess
import sys


# ---------------- FUNCTIONS ---------------- #

def open_login():
    subprocess.Popen([sys.executable, "login.py"])


def open_register():
    subprocess.Popen([sys.executable, "register.py"])


def open_analytics():
    subprocess.Popen([sys.executable, "analytics.py"])


def exit_app():
    root.withdraw()


# ---------------- GUI ---------------- #

root = tk.Tk()

root.title("Smart Queue Management System")
root.geometry("700x500")
root.configure(bg="#FFFFE0")

title = tk.Label(
    root,
    text="🏥 Smart Queue Management System",
    font=("Arial", 24, "bold"),
    bg="#E3F2FD",
    fg="black"      
)
title.pack(pady = 30)

subtitle = tk.Label(
    root,
    text="Hospital • Bank • Government Office Queue Management",
    font=("Arial", 12, "bold"),
    bg="#FFFFE0",      # Same as window background
    fg="green"         # Text color only
)
subtitle.pack(pady=5)

# ---------------- Buttons ---------------- #

tk.Button(
    root,
    text="Login",
    font=("Arial", 14),
    bg="#90EE90",
    fg="white",
    width=25,
    height=2,
    command=open_login
).pack(pady=15)

tk.Button(
    root,
    text="Register",
    font=("Arial", 14),
    bg="#90EE90",
    fg="white",
    width=25,
    height=2,
    command=open_register
).pack(pady=15)

tk.Button(
    root,
    text="Analytics",
    font=("Arial", 14),
    bg="#90EE90",
    fg="white",
    width=25,
    height=2,
    command=open_analytics
).pack(pady=15)

tk.Button(
    root,
    text="Exit",
    font=("Arial", 14),
    bg="#90EE90",
    fg="white",
    width=25,
    height=2,
    command=exit_app
).pack(pady=30)

footer = tk.Label(
    root,
    text="Developed using Python + Tkinter + SQLite",
    font=("Arial", 10),
    bg="#E3F2FD",
    fg="gray"
)
footer.pack(side="bottom", pady=10)

root.mainloop()