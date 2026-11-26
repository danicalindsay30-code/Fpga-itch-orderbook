stocks = ["AAPL", "MSFT", "AAPL", "NVDA", "MSFT", "TSLA"]
stocks_set = set()
for stock in stocks:
    stocks_set. add(stock)
    if stock == "AAPL":
        print("AAPL stock exists")
    else:
        print("The AAPL stock doesn't exist")
print(stocks_set)

stocks_set.add("AMZN")
print(f"{stocks_set}")

stocks_set.remove("NVDA")
print(f"{stocks}")

print(f"The number of unique stocks is {len(stocks_set)}")


