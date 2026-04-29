balance = 10000
shares = 0
history = []
level = 1

def reset():
    global balance, shares, history, level
    balance = 10000
    shares = 0
    history = []
    level = 1

def buy(price):
    global balance, shares
    if balance >= price:
        shares += 1
        balance -= price
        history.append(f"BUY at {round(price,2)}")

def sell(price):
    global balance, shares
    if shares > 0:
        shares -= 1
        balance += price
        history.append(f"SELL at {round(price,2)}")

def get_status(price):
    portfolio = balance + shares * price
    return balance, shares, portfolio, history, level