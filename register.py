import tkinter as tk
from tkinter import ttk, messagebox
import sqlite3

# ---------------- Register Function ---------------- #

def register():
    name = name_entry.get().strip()
    email = email_entry.get().strip()
    password = password_entry.get().strip()
    role = role_var.get()

    if name == "" or email == "" or password == "":
        messagebox.showerror("Error", "Please fill all fields.")
        return

    conn = sqlite3.connect("queue_system.db")
    cursor = conn.cursor()

    try:
        cursor.execute("""
            INSERT INTO users(name, email, password, role)
            VALUES (?, ?, ?, ?)
        """, (name, email, password, role))

        conn.commit()

        messagebox.showinfo("Success", "Registration Successful!")

        name_entry.delete(0, tk.END)
        email_entry.delete(0, tk.END)
        password_entry.delete(0, tk.END)
        role_var.set("Customer")

    except sqlite3.IntegrityError:
        messagebox.showerror("Error", "Email already exists!")

    conn.close()


# ---------------- GUI ---------------- #

root = tk.Tk()
root.title("Smart Queue System - Register")
root.geometry("500x500")
root.configure(bg="#EAF4FC")

title = tk.Label(
    root,
    text="Create Account",
    font=("Arial", 20, "bold"),
    bg="#EAF4FC",
    fg="#003366"
)
title.pack(pady=20)

# Name
tk.Label(root, text="Full Name", bg="#EAF4FC", font=("Arial", 12)).pack()
name_entry = tk.Entry(root, width=35, font=("Arial", 12))
name_entry.pack(pady=5)

# Email
tk.Label(root, text="Email", bg="#EAF4FC", font=("Arial", 12)).pack()
email_entry = tk.Entry(root, width=35, font=("Arial", 12))
email_entry.pack(pady=5)

# Password
tk.Label(root, text="Password", bg="#EAF4FC", font=("Arial", 12)).pack()
password_entry = tk.Entry(root, show="*", width=35, font=("Arial", 12))
password_entry.pack(pady=5)

# Role
tk.Label(root, text="Select Role", bg="#EAF4FC", font=("Arial", 12)).pack()

role_var = tk.StringVar()
role_var.set("Customer")

roles = ttk.Combobox(
    root,
    textvariable=role_var,
    values=["Customer", "Admin"],
    state="readonly",
    width=32
)
roles.pack(pady=5)

# Register Button
register_btn = tk.Button(
    root,
    text="Register",
    font=("Arial", 12, "bold"),
    bg="#007ACC",
    fg="white",
    width=20,
    command=register
)
register_btn.pack(pady=25)

root.mainloop()