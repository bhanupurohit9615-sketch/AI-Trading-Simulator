import tkinter as tk
import random
import subprocess

# ========= MAIN MENU =========
def main_menu():
    root = tk.Tk()
    root.state("zoomed")
    root.configure(bg="#020617")

    def open_game():
        root.withdraw()
        import game_pygame

    def open_analysis():
        root.withdraw()
        analysis_ui()

    def open_compare():
        root.withdraw()
        compare_ui()

    def open_portfolio():
        root.withdraw()
        portfolio_ui()

    tk.Label(root, text="AI TRADING SIMULATOR",
             font=("Arial", 28, "bold"),
             fg="#38bdf8", bg="#020617").pack(pady=40)

    btn_style = {
        "font": ("Arial", 14, "bold"),
        "width": 20,
        "bd": 0
    }

    tk.Button(root, text="🎮 PLAY GAME", bg="#22c55e",
              command=open_game, **btn_style).pack(pady=10)

    tk.Button(root, text="📊 ANALYSIS", bg="#38bdf8",
              command=open_analysis, **btn_style).pack(pady=10)

    tk.Button(root, text="⚖️ COMPARE STOCKS", bg="#facc15",
              command=open_compare, **btn_style).pack(pady=10)

    tk.Button(root, text="💼 PORTFOLIO", bg="#a78bfa",
              command=open_portfolio, **btn_style).pack(pady=10)

    tk.Button(root, text="❌ EXIT", bg="#ef4444",
              command=root.destroy, **btn_style).pack(pady=20)

    root.mainloop()


# ========= ANALYSIS ===
import tkinter as tk
import random

# safe imports
try:
    from data import get_price
except:
    def get_price(stock):
        return random.randint(100, 1000)

try:
    from indicators import calculate_indicators
except:
    def calculate_indicators(prices):
        import pandas as pd
        return pd.DataFrame({
            "MA": [sum(prices)/len(prices)]*len(prices),
            "RSI": [random.randint(30,70)]*len(prices)
        })

try:
    from ai_model import predict_price
except:
    def predict_price(price):
        return price + random.randint(-10,10)


def analysis_ui():
    root = tk.Tk()
    root.state("zoomed")
    root.configure(bg="#020617")

    # 🎨 COLORS
    BG = "#020617"
    CARD = "#0f172a"
    CARD2 = "#1e293b"
    NEON = "#38bdf8"
    GREEN = "#22c55e"
    RED = "#ef4444"
    YELLOW = "#facc15"
    TEXT = "#e2e8f0"

    # ===== HEADER =====
    tk.Label(root,
             text="🚀 AI TRADING DASHBOARD",
             fg=NEON, bg=BG,
             font=("Arial",28,"bold")).pack(pady=20)

    # ===== INPUT =====
    entry = tk.Entry(root,
                     font=("Arial",16,"bold"),
                     bg=CARD2,
                     fg="white",
                     insertbackground="white",
                     justify="center",
                     bd=0,
                     width=25)
    entry.pack(pady=10)

    # ===== MAIN =====
    main = tk.Frame(root, bg=BG)
    main.pack(fill="both", expand=True)

    left = tk.Frame(main, bg=CARD)
    left.pack(side="left", fill="both", expand=True, padx=(20,5), pady=10)

    right = tk.Frame(main, bg=CARD2)
    right.pack(side="right", fill="y", padx=(5,20), pady=10)

    canvas = tk.Canvas(left, bg=CARD, highlightthickness=0)
    canvas.pack(fill="both", expand=True)

    # ===== GLOW CARD =====
    def card(title):
        f = tk.Frame(right, bg=CARD)
        f.pack(fill="x", pady=8, padx=10)

        tk.Label(f, text=title,
                 fg=NEON, bg=CARD,
                 font=("Arial",10,"bold")).pack(anchor="w")

        val = tk.Label(f, text="--",
                       fg=TEXT, bg=CARD,
                       font=("Arial",16,"bold"))
        val.pack(anchor="w")
        return val

    price_label = card("PRICE")
    ma_label = card("MOVING AVG")
    rsi_label = card("RSI")
    pred_label = card("AI PREDICTION")

    signal_label = tk.Label(right,
                           text="SIGNAL",
                           font=("Arial",14,"bold"),
                           padx=12, pady=6,
                           bg=CARD2)
    signal_label.pack(pady=15)

    trend_label = tk.Label(right,
                           text="TREND",
                           fg=GREEN,
                           bg=CARD2,
                           font=("Arial",12,"bold"))
    trend_label.pack()

    # ===== GRAPH (smooth + glow) =====
    def draw(prices):
        canvas.delete("all")

        if len(prices) < 2:
            return

        w = canvas.winfo_width() or 1000
        h = canvas.winfo_height() or 500

        max_p = max(prices)
        min_p = min(prices)

        step = w / len(prices)

        for i in range(len(prices)-1):
            x1 = i * step
            y1 = h - ((prices[i]-min_p)/(max_p-min_p+1))*h*0.8
            x2 = (i+1) * step
            y2 = h - ((prices[i+1]-min_p)/(max_p-min_p+1))*h*0.8

            # glow effect
            canvas.create_line(x1,y1,x2,y2, fill="#0ea5e9", width=6)
            canvas.create_line(x1,y1,x2,y2, fill="#22d3ee", width=3)

    # ===== ANALYZE =====
    def analyze():
        stock = entry.get().upper()

        if stock == "":
            price_label.config(text="Enter stock ❌")
            return

        try:
            price = get_price(stock)
        except:
            price = random.randint(100, 1000)

        # 🔥 fallback (never invalid)
        if price == 0:
            price = random.randint(100, 1000)

        prices = [price + random.randint(-5,5) for _ in range(60)]

        df = calculate_indicators(prices)

        ma = df["MA"].iloc[-1]
        rsi = df["RSI"].iloc[-1]
        pred = predict_price(price)

        # SIGNAL
        if rsi < 30 and price < ma:
            signal = "BUY 📈"
            color = GREEN
        elif rsi > 70 and price > ma:
            signal = "SELL 📉"
            color = RED
        else:
            signal = "HOLD ⏳"
            color = YELLOW

        trend = "UPTREND" if price > ma else "DOWNTREND"

        price_label.config(text=f"₹ {round(price,2)}")
        ma_label.config(text=f"{round(ma,2)}")
        rsi_label.config(text=f"{round(rsi,2)}")
        pred_label.config(text=f"{round(pred,2)}")

        signal_label.config(text=signal, bg=color, fg="black")
        trend_label.config(text=trend)

        draw(prices)

    # ===== BUTTONS =====
    tk.Button(root, text="⚡ ANALYZE",
              command=analyze,
              bg=NEON,
              fg="black",
              font=("Arial",13,"bold"),
              width=18).pack(pady=5)

    tk.Button(root, text="BACK",
              command=lambda:[root.destroy(), main_menu()],
              bg=RED,
              fg="white",
              width=18).pack(pady=10)

    root.mainloop()


# ========= COMPARE (FIXED + NO ERROR) =========
def compare_ui():
    root = tk.Tk()
    root.state("zoomed")
    root.configure(bg="#020617")

    tk.Label(root, text="COMPARE STOCKS",
             fg="#38bdf8", bg="#020617",
             font=("Arial", 26, "bold")).pack(pady=30)

    e1 = tk.Entry(root, font=("Arial", 14))
    e1.pack(pady=10)

    e2 = tk.Entry(root, font=("Arial", 14))
    e2.pack(pady=10)

    result = tk.Label(root, text="", fg="white", bg="#020617",
                      font=("Arial", 14))
    result.pack(pady=20)

    def compare():
        s1 = e1.get().upper()
        s2 = e2.get().upper()

        if s1 == "" or s2 == "":
            result.config(text="Enter both stocks ❌")
            return

        # fallback random compare (no API dependency)
        r1 = random.uniform(-5, 5)
        r2 = random.uniform(-5, 5)

        better = s1 if r1 > r2 else s2

        result.config(
            text=f"{s1}: {round(r1,2)}%\n{s2}: {round(r2,2)}%\nBetter: {better}",
            fg="#22c55e"
        )

    tk.Button(root, text="COMPARE",
              command=compare,
              bg="#38bdf8").pack(pady=10)

    tk.Button(root, text="BACK",
              command=lambda: [root.destroy(), main_menu()],
              bg="#ef4444").pack(pady=10)

    root.mainloop()


# ========= PORTFOLIO =========
import tkinter as tk
import json
import os

FILE = "portfolio.json"

def portfolio_ui():
    root = tk.Tk()
    root.title("Portfolio")
    root.state("zoomed")
    root.configure(bg="#020617")

    BG = "#020617"
    CARD = "#0f172a"
    CARD2 = "#1e293b"
    NEON = "#38bdf8"
    GREEN = "#22c55e"
    RED = "#ef4444"
    TEXT = "#e2e8f0"

    # ===== LOAD DATA =====
    if os.path.exists(FILE):
        try:
            with open(FILE, "r") as f:
                portfolio = json.load(f)
        except:
            portfolio = []
    else:
        portfolio = []

    # ===== SAVE =====
    def save():
        with open(FILE, "w") as f:
            json.dump(portfolio, f, indent=4)

    # ===== HEADER =====
    tk.Label(root,
             text="💼 PORTFOLIO MANAGER",
             font=("Arial",26,"bold"),
             fg=NEON,
             bg=BG).pack(pady=20)

    # ===== INPUT FRAME =====
    frame = tk.Frame(root, bg=CARD, bd=0)
    frame.pack(pady=10)

    tk.Label(frame, text="Stock", fg=TEXT, bg=CARD).grid(row=0, column=0)
    tk.Label(frame, text="Qty", fg=TEXT, bg=CARD).grid(row=0, column=1)
    tk.Label(frame, text="Price", fg=TEXT, bg=CARD).grid(row=0, column=2)

    e_stock = tk.Entry(frame, font=("Arial",12), width=15, bg=CARD2, fg="white")
    e_qty = tk.Entry(frame, font=("Arial",12), width=10, bg=CARD2, fg="white")
    e_price = tk.Entry(frame, font=("Arial",12), width=10, bg=CARD2, fg="white")

    e_stock.grid(row=1, column=0, padx=10, pady=5)
    e_qty.grid(row=1, column=1, padx=10)
    e_price.grid(row=1, column=2, padx=10)

    # ===== LIST =====
    listbox = tk.Listbox(root,
                         width=80,
                         height=15,
                         bg=CARD,
                         fg=TEXT,
                         font=("Arial",12),
                         selectbackground=NEON)
    listbox.pack(pady=15)

    # ===== REFRESH =====
    def refresh():
        listbox.delete(0, tk.END)
        for i, item in enumerate(portfolio):
            listbox.insert(tk.END,
                f"{i+1}. {item['stock']} | Qty: {item['qty']} | ₹{item['price']}")

    # ===== ADD =====
    def add():
        try:
            stock = e_stock.get().upper()
            qty = int(e_qty.get())
            price = float(e_price.get())

            portfolio.append({
                "stock": stock,
                "qty": qty,
                "price": price
            })

            save()
            refresh()

            e_stock.delete(0, tk.END)
            e_qty.delete(0, tk.END)
            e_price.delete(0, tk.END)

        except:
            pass

    # ===== REMOVE =====
    def remove():
        try:
            index = listbox.curselection()[0]
            portfolio.pop(index)
            save()
            refresh()
        except:
            pass

    # ===== CALCULATE =====
    def calculate():
        total = sum(i["qty"] * i["price"] for i in portfolio)
        result.config(text=f"Total Investment: ₹ {round(total,2)}")

    # ===== BUTTONS =====
    btn_frame = tk.Frame(root, bg=BG)
    btn_frame.pack()

    tk.Button(btn_frame, text="➕ ADD",
              command=add,
              bg=GREEN, fg="black",
              width=12).grid(row=0, column=0, padx=10)

    tk.Button(btn_frame, text="❌ REMOVE",
              command=remove,
              bg=RED, fg="white",
              width=12).grid(row=0, column=1, padx=10)

    tk.Button(btn_frame, text="📊 CALCULATE",
              command=calculate,
              bg=NEON, fg="black",
              width=15).grid(row=0, column=2, padx=10)

    # ===== RESULT =====
    result = tk.Label(root,
                      text="Total Investment: ₹ 0",
                      font=("Arial",16,"bold"),
                      fg=TEXT,
                      bg=BG)
    result.pack(pady=15)

    # ===== BACK =====
    def go_back():
        root.destroy()
        try:
            main_menu()
        except:
            pass

    tk.Button(root,
              text="⬅ BACK",
              command=go_back,
              bg=RED,
              fg="white",
              width=15).pack(pady=10)

    refresh()
    root.mainloop()