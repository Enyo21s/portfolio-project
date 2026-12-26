# Create an empty list
portfolio=[]
allowed_markets=["USA", "ARG", "CRY"]
# Add validation script
while True:
    asset_code = input("Enter an asset code ('DONE' to exit): ").strip().upper()
    if asset_code == "DONE":
        break
    if asset_code == "":
        print("Asset code cannot be empty.")
        continue
    if len(asset_code) < 6 or 9 < len(asset_code):
        print("Out of range")
        continue
    if asset_code[3] != "-":
        print("ERROR-01")
        continue
    #saving market symbol
    market = asset_code[:3]
    if market not in allowed_markets:
        print("Unknown market")
        continue
    symbol = asset_code[4:]
    if " " in symbol or "-" in symbol:
        print("ERROR-02")
        continue
    if asset_code in portfolio:
        print("Asset code is already in your portfolio.")  
        continue
    portfolio.append(asset_code) 
    print(f"Asset code: {asset_code} Total: {len(portfolio)}")
if len(portfolio) == 0:
    print("No asset codes found.")
else:
    for code in portfolio:
        market = code[:3]
        symbol = code[4:]
        short_id = market[0] + symbol[:2] + code[-1]
        if market == "CRY" or symbol == "NVDA":
            category = "HIGH_VOLATILITY"
        elif market == "ARG":
            category = "LOCAL_MARKET"
        else:
            category = "CORE_EQUITY"
        print(f"code: {code} |market: {market} |symbol:{symbol} |short_id: {short_id} |category: {category}")