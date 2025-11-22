import time
import threading
import tkinter as tk
from tkinter import ttk

running = False

rainbow_colors = ["red", "orange", "yellow", "green", "cyan", "blue", "violet"]
emoji_list = ["🚀", "😂", "🔥", "🐱‍👤", "🏎️", "👻", "🐍", "🌟", "💣", "❤️"]

def update_emoji_choice(event):
    entry_emoji.delete(0, tk.END)
    entry_emoji.insert(0, emoji_selector.get())

def start_animation():
    global running
    running = True

    emoji = entry_emoji.get()
    speed = float(speed_spinbox.get())
    loops = int(loop_spinbox.get())

    indent = 0
    indentIncreasing = True
    count = 0
    color_index = 0

    def animate():
        nonlocal indent, indentIncreasing, count, color_index

        while running and count < loops:
            label_display.config(text=(" " * indent) + emoji, fg=rainbow_colors[color_index])
            color_index = (color_index + 1) % len(rainbow_colors)
            time.sleep(speed)

            if indentIncreasing:
                indent += 1
                if indent == 20:
                    indentIncreasing = False
            else:
                indent -= 1
                if indent == 0:
                    indentIncreasing = True
                    count += 1

        label_display.config(text="🏁 Selesai 🏁", fg="white")

    threading.Thread(target=animate).start()

def stop_animation():
    global running
    running = False
    label_display.config(text="⛔ Dihentikan", fg="red")


root = tk.Tk()
root.title("Emoji Rainbow Animation")
root.geometry("500x420")
root.resizable(False, False)
root.configure(bg="#1a1a1a")

title = tk.Label(root, text="🌈 Emoji Rainbow Animation 🌈",
                 font=("Arial", 16, "bold"), fg="cyan", bg="#1a1a1a")
title.pack(pady=10)

frame = tk.Frame(root, bg="#1a1a1a")
frame.pack(pady=10)

tk.Label(frame, text="Pilih Emoji:", fg="white", bg="#1a1a1a").grid(row=0, column=0, sticky="w")
entry_emoji = tk.Entry(frame, width=20)
entry_emoji.insert(0, "🚀")
entry_emoji.grid(row=0, column=1, pady=5)

emoji_selector = ttk.Combobox(frame, values=emoji_list, width=8)
emoji_selector.set("🚀")
emoji_selector.grid(row=0, column=2, padx=10)
emoji_selector.bind("<<ComboboxSelected>>", update_emoji_choice)

tk.Label(frame, text="Kecepatan:", fg="white", bg="#1a1a1a").grid(row=1, column=0, sticky="w")
speed_spinbox = tk.Spinbox(frame, from_=0.05, to=0.5, increment=0.01, width=10)
speed_spinbox.delete(0, tk.END)
speed_spinbox.insert(0, "0.1")
speed_spinbox.grid(row=1, column=1, pady=5)

tk.Label(frame, text="Jumlah Loop:", fg="white", bg="#1a1a1a").grid(row=2, column=0, sticky="w")
loop_spinbox = tk.Spinbox(frame, from_=1, to=50, width=10)
loop_spinbox.delete(0, tk.END)
loop_spinbox.insert(0, "5")
loop_spinbox.grid(row=2, column=1, pady=5)

label_display = tk.Label(root, text="", font=("Consolas", 22, "bold"), fg="yellow", bg="#1a1a1a")
label_display.pack(pady=35)

button_start = ttk.Button(root, text="▶ Mulai", command=start_animation)
button_start.pack(side="left", padx=60, pady=10)

button_stop = ttk.Button(root, text="⛔ Stop", command=stop_animation)
button_stop.pack(side="right", padx=60, pady=10)

root.mainloop()
