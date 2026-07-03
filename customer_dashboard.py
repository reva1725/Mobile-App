import tkinter as tk
from tkinter import messagebox
import sqlite3
from datetime import datetime


# ---------------- CUSTOMER DASHBOARD ---------------- #

class CustomerDashboard:

    def __init__(self, root, email):

        self.root = root
        self.email = email

        self.root.title("Customer Dashboard")
        self.root.geometry("700x500")
        self.root.configure(bg="#E8F5E9")

        title = tk.Label(
            root,
            text="Customer Dashboard",
            font=("Arial", 22, "bold"),
            bg="#E8F5E9",
            fg="black"
        )

        title.pack(pady=20)

        tk.Button(
            root,
            text="Book Token",
            width=25,
            font=("Arial", 13),
            bg="#F08080",
            fg="white",
            command=self.book_token
        ).pack(pady=10)

        tk.Button(
            root,
            text="View My Token",
            width=25,
            font=("Arial", 13),
            bg="#F08080",
            fg="white",
            command=self.view_token
        ).pack(pady=10)

        tk.Button(
            root,
            text="Logout",
            width=25,
            font=("Arial", 13),
            bg="#F08080",
            fg="white",
            command=root.destroy
        ).pack(pady=30)

    # ---------------- BOOK TOKEN ---------------- #

    def book_token(self):

        win = tk.Toplevel(self.root)
        win.title("Book Token")
        win.geometry("500x400")

        tk.Label(
            win,
            text="Select Service",
            font=("Arial", 14)
        ).pack(pady=20)

        service_var = tk.StringVar()

        services = [
            "General Enquiry",
            "Cash Counter",
            "Document Verification",
            "Account Opening"
        ]

        service_var.set(services[0])

        option = tk.OptionMenu(
            win,
            service_var,
            *services
        )

        option.pack()

        result = tk.Label(
            win,
            font=("Arial", 12)
        )

        result.pack(pady=20)

        def save_token():

            conn = sqlite3.connect("queue_system.db")
            cursor = conn.cursor()

            cursor.execute(
                "SELECT MAX(token_number) FROM tokens"
            )

            row = cursor.fetchone()

            if row[0] is None:
                token = 1
            else:
                token = row[0] + 1

            waiting = (token - 1) * 5

            cursor.execute("""
            INSERT INTO tokens
            (user_email,service,token_number,status,booking_time)
            VALUES(?,?,?,?,?)
            """,
            (
                self.email,
                service_var.get(),
                token,
                "Waiting",
                datetime.now().strftime("%d-%m-%Y %H:%M")
            ))

            conn.commit()
            conn.close()

            result.config(
                text=f"""
Token Booked Successfully

Token Number : {token}

Estimated Waiting Time

{waiting} Minutes
"""
            )

            messagebox.showinfo(
                "Success",
                f"Token {token} booked successfully!"
            )

        tk.Button(
            win,
            text="Confirm Booking",
            bg="green",
            fg="white",
            command=save_token
        ).pack(pady=20)

    # ---------------- VIEW TOKEN ---------------- #

    def view_token(self):

        conn = sqlite3.connect("queue_system.db")
        cursor = conn.cursor()

        cursor.execute("""
        SELECT token_number,
               service,
               status
        FROM tokens
        WHERE user_email=?
        ORDER BY token_number DESC
        LIMIT 1
        """, (self.email,))

        row = cursor.fetchone()

        conn.close()

        if row:

            messagebox.showinfo(
                "My Token",
                f"""
Token Number : {row[0]}

Service : {row[1]}

Status : {row[2]}
"""
            )

        else:

            messagebox.showinfo(
                "Token",
                "No token booked yet."
            )


# ---------------- TEST ---------------- #

if __name__ == "__main__":

    root = tk.Tk()

    app = CustomerDashboard(
        root,
        "customer@gmail.com"
    )

    root.mainloop()