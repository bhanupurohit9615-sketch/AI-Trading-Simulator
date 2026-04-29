def run_backtest(data):
    balance = 10000
    shares = 0

    # Dynamic close column fix
    close_col = [col for col in data.columns if 'Close' in col][0]

    for i in range(len(data)):
        if data['RSI'].iloc[i] < 30:
            shares += 1
            balance -= data[close_col].iloc[i]

        elif data['RSI'].iloc[i] > 70 and shares > 0:
            shares -= 1
            balance += data[close_col].iloc[i]

    return float(balance)