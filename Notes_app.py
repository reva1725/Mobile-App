import tkinter as tk
from tkinter import messagebox
import os

FILE_NAME = "notes.txt"

# Load notes from file
def load_notes():
    notes_listbox.delete(0, tk.END)

    if os.path.exists(FILE_NAME):
        with open(FILE_NAME, "r", encoding="utf-8") as file:
            notes = file.readlines()

        for note in notes:
            notes_listbox.insert(tk.END, note.strip())

# Save notes to file
def save_notes():
    with open(FILE_NAME, "w", encoding="utf-8") as file:
        for i in range(notes_listbox.size()):
            file.write(notes_listbox.get(i) + "\n")

# Add new note
def add_note():
    note = note_entry.get("1.0", tk.END).strip()

    if note == "":
        messagebox.showwarning("Warning", "Please enter a note!")
        return

    notes_listbox.insert(tk.END, note)
    save_notes()

    note_entry.delete("1.0", tk.END)

    messagebox.showinfo("Success", "Note added successfully!")

# View all notes
def view_notes():
    load_notes()

# Delete selected note
def delete_note():
    selected = notes_listbox.curselection()

    if not selected:
        messagebox.showwarning("Warning", "Select a note to delete!")
        return

    notes_listbox.delete(selected[0])
    save_notes()

    messagebox.showinfo("Success", "Note deleted successfully!")

# Edit selected note
def edit_note():
    selected = notes_listbox.curselection()

    if not selected:
        messagebox.showwarning("Warning", "Select a note to edit!")
        return

    note_entry.delete("1.0", tk.END)
    note_entry.insert(tk.END, notes_listbox.get(selected[0]))

    edit_btn.config(
        text="Save Changes",
        command=lambda: save_edit(selected[0])
    )

# Save edited note
def save_edit(index):
    new_note = note_entry.get("1.0", tk.END).strip()

    if new_note == "":
        messagebox.showwarning("Warning", "Note cannot be empty!")
        return

    notes_listbox.delete(index)
    notes_listbox.insert(index, new_note)

    save_notes()

    note_entry.delete("1.0", tk.END)

    edit_btn.config(
        text="Edit Note",
        command=edit_note
    )

    messagebox.showinfo("Success", "Note updated successfully!")

# Delete all notes
def delete_all():
    confirm = messagebox.askyesno(
        "Confirm Delete",
        "Are you sure you want to delete all notes?"
    )

    if confirm:
        notes_listbox.delete(0, tk.END)
        save_notes()

        messagebox.showinfo("Success", "All notes deleted!")

# Main Window
root = tk.Tk()
root.title("📝 Notes App")
root.geometry("700x550")
root.resizable(False, False)

# Heading
title = tk.Label(
    root,
    text="📝 Notes App",
    font=("Arial", 22, "bold")
)
title.pack(pady=10)

# Note input box
note_entry = tk.Text(
    root,
    height=5,
    width=70,
    font=("Arial", 11)
)
note_entry.pack(pady=10)

# Buttons Frame
button_frame = tk.Frame(root)
button_frame.pack(pady=10)

add_btn = tk.Button(
    button_frame,
    text="Add Note",
    width=12,
    command=add_note
)
add_btn.grid(row=0, column=0, padx=5)

edit_btn = tk.Button(
    button_frame,
    text="Edit Note",
    width=12,
    command=edit_note
)
edit_btn.grid(row=0, column=1, padx=5)

delete_btn = tk.Button(
    button_frame,
    text="Delete Note",
    width=12,
    command=delete_note
)
delete_btn.grid(row=0, column=2, padx=5)

delete_all_btn = tk.Button(
    button_frame,
    text="Delete All",
    width=12,
    command=delete_all
)
delete_all_btn.grid(row=0, column=3, padx=5)

view_btn = tk.Button(
    button_frame,
    text="View All",
    width=12,
    command=view_notes
)
view_btn.grid(row=0, column=4, padx=5)

# Notes List
notes_listbox = tk.Listbox(
    root,
    width=90,
    height=18,
    font=("Arial", 11)
)
notes_listbox.pack(pady=15)

# Load notes when app starts
load_notes()

root.mainloop()