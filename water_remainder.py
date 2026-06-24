import tkinter as tk
from tkinter import messagebox
import winsound

def remind_water():
    winsound.Beep(1000, 1000)
    messagebox.showinfo(
        "💧 Water Reminder",
        "Time to drink a glass of water!"
    )

    # Remind again after 1 hour (3600000 milliseconds)
    root.after(60000, remind_water) #1 minute

root = tk.Tk()
root.title("Water Reminder App")
root.geometry("300x200")

title = tk.Label(
    root,
    text="💧 Water Reminder",
    font=("Arial", 16, "bold")
)
title.pack(pady=20)

info = tk.Label(
    root,
    text="You will be reminded every hour\nto drink water.",
    font=("Arial", 11)
)
info.pack(pady=10)

start_btn = tk.Button(
    root,
    text="Start Reminder",
    font=("Arial", 12),
    command=remind_water
)
start_btn.pack(pady=20)

root.mainloop()