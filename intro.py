import tkinter as tk
from sound import play_music

def show_intro(start_callback):
    root = tk.Tk()
    root.state("zoomed")
    root.configure(bg="black")

    text = tk.Label(root,
        text="⚡ AI TRADING SIMULATOR ⚡",
        fg="#00ff9f",
        bg="black",
        font=("Arial",30,"bold"))
    text.pack(expand=True)

    sub = tk.Label(root,
        text="Loading Intelligence...",
        fg="white",
        bg="black",
        font=("Arial",14))
    sub.pack()

    def start():
        root.destroy()
        start_callback()

    # blink effect
    def blink():
        current = text.cget("fg")
        text.config(fg="black" if current=="#00ff9f" else "#00ff9f")
        root.after(500, blink)

    blink()

    play_music()

    root.after(3000, start)  # 3 sec intro
    root.mainloop()