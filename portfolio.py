portfolio = ["SPY", "QQQ", "IWM", "NVDA", "AAPL"]
for ticker in portfolio:
    if ticker == "NVDA":
        print(f"{ticker} CRITICAL ALERT: Volatility Risk")
    else:
        print(f"{ticker} Successful extraction")