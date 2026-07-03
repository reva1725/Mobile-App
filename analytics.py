import tkinter as tk
import sqlite3
import matplotlib.pyplot as plt
from tkinter import messagebox


# ---------------- DATABASE ---------------- #

def get_counts():

    conn = sqlite3.connect("queue_system.db")
    cursor = conn.cursor()

    cursor.execute("SELECT COUNT(*) FROM tokens")
    total = cursor.fetchone()[0]

    cursor.execute("SELECT COUNT(*) FROM tokens WHERE status='Waiting'")
    waiting = cursor.fetchone()[0]

    cursor.execute("SELECT COUNT(*) FROM tokens WHERE status='Completed'")
    completed = cursor.fetchone()[0]

    conn.close()

    return total, waiting, completed


# ---------------- BAR CHART ---------------- #

def show_bar_chart():

    total, waiting, completed = get_counts()

    labels = ["Total", "Waiting", "Completed"]
    values = [total, waiting, completed]

    plt.figure(figsize=(6,5))
    plt.bar(labels, values)

    plt.title("Queue Analytics")
    plt.xlabel("Category")
    plt.ylabel("Number of Tokens")

    plt.show()


# ---------------- PIE CHART ---------------- #

def show_pie_chart():

    total, waiting, completed = get_counts()

    if total == 0:
        messagebox.showinfo("Analytics", "No data available.")
        return

    plt.figure(figsize=(6,6))

    plt.pie(
        [waiting, completed],
        labels=["Waiting", "Completed"],
        autopct="%1.1f%%",
        startangle=90
    )

    plt.title("Queue Status")

    plt.show()


# ---------------- REFRESH ---------------- #

def refresh():

    total, waiting, completed = get_counts()

    total_label.config(text=f"Total Tokens : {total}")
    waiting_label.config(text=f"Waiting : {waiting}")
    completed_label.config(text=f"Completed : {completed}")


# ---------------- GUI ---------------- #

root = tk.Tk()

root.title("Queue Analytics")

root.geometry("500x400")

root.configure(bg="#F5F5F5")

title = tk.Label(
    root,
    text="Queue Analytics Dashboard",
    font=("Arial",20,"bold"),
    bg="#F5F5F5",
    fg="#6495ED"
)

title.pack(pady=20)

total_label = tk.Label(
    root,
    font=("Arial",14),
    bg="#F5F5F5"
)

total_label.pack(pady=10)

waiting_label = tk.Label(
    root,
    font=("Arial",14),
    bg="#F5F5F5"
)

waiting_label.pack(pady=10)

completed_label = tk.Label(
    root,
    font=("Arial",14),
    bg="#F5F5F5"
)

completed_label.pack(pady=10)

refresh()

tk.Button(
    root,
    text="Refresh",
    bg="#191970",
    fg="white",
    width=20,
    command=refresh
).pack(pady=10)

tk.Button(
    root,
    text="Bar Chart",
    bg="#191970",
    fg="white",
    width=20,
    command=show_bar_chart
).pack(pady=10)

tk.Button(
    root,
    text="Pie Chart",
    bg="#191970",
    fg="white",
    width=20,
    command=show_pie_chart
).pack(pady=10)

root.mainloop()