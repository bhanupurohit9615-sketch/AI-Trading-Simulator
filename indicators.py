import pandas as pd

def calculate_indicators(prices):
    df = pd.DataFrame(prices, columns=["Close"])

    df["MA"] = df["Close"].rolling(5).mean()

    delta = df["Close"].diff()
    gain = delta.clip(lower=0).rolling(5).mean()
    loss = -delta.clip(upper=0).rolling(5).mean()
    rs = gain / loss
    df["RSI"] = 100 - (100 / (1 + rs))

    return df