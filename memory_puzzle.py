import tkinter as tk
import random
from PIL import Image, ImageTk

root = tk.Tk()
root.title("Memory Puzzle Game")
root.geometry("500x550")

# Load images
image_files = [
    r"D:\RevaApp\img1.png",
    r"D:\RevaApp\img1.png",
    r"D:\RevaApp\img2.png",
    r"D:\RevaApp\img2.png",
    r"D:\RevaApp\img3.png",
    r"D:\RevaApp\img3.png",
    r"D:\RevaApp\img4.png",
    r"D:\RevaApp\img4.png"
]

# Resize images
images = []
for file in image_files:
    img = Image.open(file)
    img = img.resize((70, 70))
    images.append(ImageTk.PhotoImage(img))

# Duplicate images for matching pairs
cards = images * 2
random.shuffle(cards)

# Back side image
back_img = tk.PhotoImage(width=70, height=70)

buttons = []
first = None
second = None
lock = False
matches = 0

revealed = [False] * 16

def check_match():
    global first, second, lock, matches

    if cards[first] == cards[second]:
        buttons[first]["state"] = "disabled"
        buttons[second]["state"] = "disabled"
        matches += 1

        if matches == 8:
            result_label.config(text="🎉 You Won! 🎉")

    else:
        buttons[first].config(image=back_img)
        buttons[second].config(image=back_img)

    revealed[first] = False if cards[first] != cards[second] else True
    revealed[second] = False if cards[first] != cards[second] else True

    first = None
    second = None
    lock = False

def card_click(index):
    global first, second, lock

    if lock:
        return

    if revealed[index]:
        return

    buttons[index].config(image=cards[index])

    if first is None:
        first = index
        revealed[index] = True

    elif second is None and index != first:
        second = index
        revealed[index] = True
        lock = True
        root.after(1000, check_match)

for i in range(16):
    btn = tk.Button(
        root,
        image=back_img,
        width=70,
        height=70,
        command=lambda i=i: card_click(i)
    )

    btn.grid(row=i // 4, column=i % 4, padx=5, pady=5)
    buttons.append(btn)

result_label = tk.Label(root, text="", font=("Arial", 18))
result_label.grid(row=5, column=0, columnspan=4, pady=20)

root.mainloop()