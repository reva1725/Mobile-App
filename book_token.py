import tkinter as tk
from tkinter import ttk, messagebox
import sqlite3
from datetime import datetime

# Change this to the logged-in user's email later
USER_EMAIL = "customer@gmail.com"

# ---------------- Book Token ---------------- #

def book_token():

    service = service_box.get()

    if service == "":
        messagebox.showerror("Error", "Please select a service")
        return

    conn = sqlite3.connect("queue_system.db")
    cursor = conn.cursor()

    # Find last token number
    cursor.execute("SELECT MAX(token_number) FROM tokens")
    result = cursor.fetchone()

    if result[0] is None:
        token = 1
    else:
        token = result[0] + 1

    booking_time = datetime.now().strftime("%d-%m-%Y %H:%M")

    cursor.execute("""
    INSERT INTO tokens
    (user_email,service,token_number,status,booking_time)
    VALUES(?,?,?,?,?)
    """,(USER_EMAIL,service,token,"Waiting",booking_time))

    conn.commit()
    conn.close()

    waiting_time = (token-1)*5

    output.config(
        text=f"""
Booking Successful

Token Number : {token}

Service : {service}

Estimated Waiting Time :
{waiting_time} Minutes
""")

    messagebox.showinfo(
        "Success",
        f"Your Token Number is {token}"
    )

# ---------------- Window ---------------- #

root=tk.Tk()

root.title("Book Token")

root.geometry("600x500")

root.configure(bg="#E8F5E9")

tk.Label(
    root,
    text="Book Your Token",
    font=("Arial",22,"bold"),
    bg="#E8F5E9",
    fg="green"
).pack(pady=20)

tk.Label(
    root,
    text="Select Service",
    font=("Arial",12),
    bg="#E8F5E9"
).pack()

service_box=ttk.Combobox(
    root,
    values=[
        "General Enquiry",
        "Cash Counter",
        "Document Verification",
        "Account Opening"
    ],
    state="readonly",
    width=30
)

service_box.pack(pady=10)

tk.Button(
    root,
    text="Book Token",
    command=book_token,
    font=("Arial",12,"bold"),
    bg="#2196F3",
    fg="white",
    width=20
).pack(pady=20)

output=tk.Label(
    root,
    text="",
    bg="#E8F5E9",
    font=("Arial",14),
    justify="left"
)

output.pack(pady=20)

root.mainloop()