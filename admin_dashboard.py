import tkinter as tk
from tkinter import messagebox
import sqlite3
import subprocess
import sys

DB_NAME = "queue_system.db"


# ---------------- DATABASE ---------------- #

def get_connection():
    return sqlite3.connect(DB_NAME)


# ---------------- VIEW QUEUE ---------------- #

def view_queue():

    queue_window = tk.Toplevel(root)
    queue_window.title("Current Queue")
    queue_window.geometry("700x400")

    listbox = tk.Listbox(queue_window, width=90, height=18)
    listbox.pack(pady=20)

    conn = get_connection()
    cursor = conn.cursor()

    cursor.execute("""
        SELECT token_number,
               user_email,
               service,
               status
        FROM tokens
        ORDER BY token_number
    """)

    rows = cursor.fetchall()

    conn.close()

    if len(rows) == 0:
        listbox.insert(tk.END, "No Tokens Available")
        return

    for row in rows:

        listbox.insert(
            tk.END,
            f"Token {row[0]} | {row[1]} | {row[2]} | {row[3]}"
        )


# ---------------- CALL NEXT TOKEN ---------------- #

def call_next():

    conn = get_connection()
    cursor = conn.cursor()

    cursor.execute("""
        SELECT token_id,
               token_number
        FROM tokens
        WHERE status='Waiting'
        ORDER BY token_number
        LIMIT 1
    """)

    token = cursor.fetchone()

    if token is None:

        messagebox.showinfo(
            "Queue",
            "No customers waiting."
        )

        conn.close()
        return

    cursor.execute("""
        UPDATE tokens
        SET status='Completed'
        WHERE token_id=?
    """, (token[0],))

    conn.commit()
    conn.close()

    messagebox.showinfo(
        "Success",
        f"Token {token[1]} has been served."
    )


# ---------------- CLEAR COMPLETED ---------------- #

def clear_completed():

    answer = messagebox.askyesno(
        "Confirm",
        "Delete all completed tokens?"
    )

    if not answer:
        return

    conn = get_connection()
    cursor = conn.cursor()

    cursor.execute("""
        DELETE FROM tokens
        WHERE status='Completed'
    """)

    conn.commit()
    conn.close()

    messagebox.showinfo(
        "Done",
        "Completed tokens deleted."
    )


# ---------------- OPEN ANALYTICS ---------------- #

def open_analytics():
    subprocess.Popen([sys.executable, "analytics.py"])


# ---------------- GUI ---------------- #

root = tk.Tk()

root.title("Admin Dashboard")

root.geometry("700x500")

root.configure(bg="#FFF8E1")

title = tk.Label(
    root,
    text="Admin Dashboard",
    font=("Arial",22,"bold"),
    bg="#FFF8E1",
    fg="black"
)

title.pack(pady=25)

tk.Button(
    root,
    text="View Queue",
    font=("Arial",13),
    width=25,
    bg="#DB7093",
    fg="white",
    command=view_queue
).pack(pady=10)

tk.Button(
    root,
    text="Call Next Token",
    font=("Arial",13),
    width=25,
    bg="#DB7093",
    fg="white",
    command=call_next
).pack(pady=10)

tk.Button(
    root,
    text="Queue Analytics",
    command=open_analytics,
    font=("Arial",13),
    width=25,
    bg="#DB7093",
    fg="white"
).pack(pady=10)

tk.Button(
    root,
    text="Clear Completed Tokens",
    font=("Arial",13),
    width=25,
    bg="#DB7093",
    fg="white",
    command=clear_completed
).pack(pady=10)

tk.Button(
    root,
    text="Exit",
    font=("Arial",13),
    width=25,
    bg="#DB7093",
    fg="white",
    command=root.destroy
).pack(pady=20)

root.mainloop()