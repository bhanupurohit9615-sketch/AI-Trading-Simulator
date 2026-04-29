import yfinance as yf

def get_price(stock):
    try:
        # Try 1 (fast intraday)
        data = yf.download(stock, period="1d", interval="1m", progress=False)

        if not data.empty:
            return float(data["Close"].iloc[-1])

        # 🔥 fallback (ALWAYS works)
        ticker = yf.Ticker(stock)
        price = ticker.history(period="5d")

        if not price.empty:
            return float(price["Close"].iloc[-1])

        return 0

    except Exception as e:
        print("ERROR:", e)
        return 0