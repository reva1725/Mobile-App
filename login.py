import tkinter as tk
from tkinter import messagebox
import sqlite3
import subprocess
import sys

# ---------------- Login Function ---------------- #

def login():
    email = email_entry.get().strip()
    password = password_entry.get().strip()

    if email == "" or password == "":
        messagebox.showerror("Error", "Please enter Email and Password")
        return

    conn = sqlite3.connect("queue_system.db")
    cursor = conn.cursor()

    cursor.execute("""
        SELECT name, role
        FROM users
        WHERE email=? AND password=?
    """, (email, password))

    user = cursor.fetchone()

    conn.close()

    if user:
        name, role = user

        messagebox.showinfo(
            "Login Successful",
            f"Welcome {name}\nRole : {role}"
        )

        root.withdraw()

        if role == "Customer":
            open_customer_dashboard(name)

        else:
            open_admin_dashboard(name)

    else:
        messagebox.showerror(
            "Login Failed",
            "Invalid Email or Password"
        )

def open_book_token():
    subprocess.Popen([sys.executable, "book_token.py"])

# ---------------- OPEN ANALYTICS ---------------- #

def open_analytics():
    subprocess.Popen([sys.executable, "analytics.py"])


# ---------------- Customer Dashboard ---------------- #

def open_customer_dashboard(name):

    window = tk.Toplevel(root)
    window.title("Customer Dashboard")
    window.geometry("700x500")
    window.configure(bg="#E8F5E9")

    tk.Label(
        window,
        text=f"Welcome {name}",
        font=("Arial",22,"bold"),
        bg="#E8F5E9",
        fg="green"
    ).pack(pady=20)

    tk.Button(
    window,
    text="Book Token",
    font=("Arial",14),
    width=25,
    command=open_book_token
).pack(pady=10)

    tk.Button(
        window,
        text="View Queue Position",
        font=("Arial",14),
        width=25
    ).pack(pady=10)

    tk.Button(
        window,
        text="Logout",
        font=("Arial",14),
        width=25,
        command=window.destroy
    ).pack(pady=30)


def call_next_token():

    conn = sqlite3.connect("queue_system.db")
    cursor = conn.cursor()

    # Find the first waiting token
    cursor.execute("""
        SELECT token_id, token_number
        FROM tokens
        WHERE status='Waiting'
        ORDER BY token_number ASC
        LIMIT 1
    """)

    token = cursor.fetchone()

    if token is None:
        messagebox.showinfo(
            "Queue",
            "No customers are waiting."
        )
        conn.close()
        return

    token_id = token[0]
    token_number = token[1]

    # Update status
    cursor.execute("""
        UPDATE tokens
        SET status='Completed'
        WHERE token_id=?
    """, (token_id,))

    conn.commit()
    conn.close()

    messagebox.showinfo(
        "Success",
        f"Token {token_number} has been served."
    )

def view_queue():

    queue_window = tk.Toplevel(root)
    queue_window.title("Current Queue")
    queue_window.geometry("650x450")

    tk.Label(
        queue_window,
        text="Current Waiting Queue",
        font=("Arial",18,"bold")
    ).pack(pady=10)

    listbox = tk.Listbox(
        queue_window,
        width=70,
        height=15,
        font=("Arial",12)
    )

    listbox.pack(pady=10)

    conn = sqlite3.connect("queue_system.db")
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

    for row in rows:
        listbox.insert(
            tk.END,
            f"Token {row[0]} | {row[1]} | {row[2]} | {row[3]}"
        )


# ---------------- Admin Dashboard ---------------- #

def open_admin_dashboard(name):

    window = tk.Toplevel(root)
    window.title("Admin Dashboard")
    window.geometry("700x500")
    window.configure(bg="#FFF8E1")

    tk.Label(
        window,
        text=f"Welcome Admin {name}",
        font=("Arial",22,"bold"),
        bg="#FFF8E1",
        fg="darkorange"
    ).pack(pady=20)

    tk.Button(
    window,
    text="View Queue",
    command=view_queue,
    font=("Arial",14),
    width=25,
    bg="#1976D2",
    fg="white"
).pack(pady=10)
    
    tk.Button(
    window,
    text="Call Next Token",
    command=call_next_token,
    font=("Arial",14),
    width=25,
    bg="green",
    fg="white"
).pack(pady=10)

    tk.Button(
    window,
    text="Queue Analytics",
    command=open_analytics,
    font=("Arial",14),
    width=25,
    bg="#FF9800",
    fg="white"
).pack(pady=10)

    tk.Button(
        window,
        text="Logout",
        font=("Arial",14),
        width=25,
        command=window.destroy
    ).pack(pady=30)




# ---------------- GUI ---------------- #

root = tk.Tk()

root.title("Smart Queue System")
root.geometry("450x350")
root.configure(bg="#EAF4FC")

tk.Label(
    root,
    text="Smart Queue System",
    font=("Arial",20,"bold"),
    bg="#EAF4FC",
    fg="#003366"
).pack(pady=20)

tk.Label(
    root,
    text="Email",
    bg="#EAF4FC",
    font=("Arial",12)
).pack()

email_entry = tk.Entry(root, width=35)
email_entry.pack(pady=5)

tk.Label(
    root,
    text="Password",
    bg="#EAF4FC",
    font=("Arial",12)
).pack()

password_entry = tk.Entry(root, show="*", width=35)
password_entry.pack(pady=5)

tk.Button(
    root,
    text="Login",
    font=("Arial",12,"bold"),
    bg="#007ACC",
    fg="white",
    width=20,
    command=login
).pack(pady=25)

root.mainloop()