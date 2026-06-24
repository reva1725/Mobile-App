import tkinter as tk
from tkinter import messagebox

running = False

def remind():
    if running:
        root.bell()
        messagebox.showinfo("Water Reminder", "💧 Time to drink water!")

        try:
            interval = int(time_entry.get()) * 60 * 1000
            root.after(interval, remind)
        except ValueError:
            messagebox.showerror("Error", "Please enter a valid number.")

def start_reminder():
    global running

    try:
        minutes = int(time_entry.get())

        if minutes <= 0:
            messagebox.showerror("Error", "Enter a number greater than 0.")
            return

        running = True
        interval = minutes * 60 * 1000

        messagebox.showinfo(
            "Started",
            f"Reminder set for every {minutes} minutes."
        )

        root.after(interval, remind)

    except ValueError:
        messagebox.showerror("Error", "Please enter a valid number.")

def stop_reminder():
    global running
    running = False
    messagebox.showinfo("Stopped", "Water reminder stopped.")

root = tk.Tk()
root.title("💧 Water Reminder")
root.geometry("400x250")

title = tk.Label(
    root,
    text="💧 Water Reminder App",
    font=("Arial", 16, "bold")
)
title.pack(pady=15)

label = tk.Label(root, text="Enter Reminder Time (Minutes)")
label.pack()

time_entry = tk.Entry(root, width=15, font=("Arial", 12))
time_entry.pack(pady=10)

time_entry.insert(0, "60")

start_btn = tk.Button(
    root,
    text="Start Reminder",
    command=start_reminder,
    width=20
)
start_btn.pack(pady=5)

stop_btn = tk.Button(
    root,
    text="Stop Reminder",
    command=stop_reminder,
    width=20
)
stop_btn.pack(pady=5)

root.mainloop()