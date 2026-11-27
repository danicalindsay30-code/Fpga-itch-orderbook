orders = {
    101: {"side": "B", "price": 10100, "shares": 50},
    102: {"side": "B", "price": 10100, "shares": 30},
    103: {"side": "S", "price": 10200, "shares": 100},
    104: {"side": "S", "price": 10300, "shares": 75},
    105: {"side": "B", "price": 10000, "shares": 20}
}

buy_id = []
sell_id = []
buy_quantity = 0 
sell_quantity = 0 
for instrument in orders:

    if orders[instrument]["side"] == "B":
        buy_quantity += orders[instrument]["shares"]
        buy_id.append(instrument)
    else:
        sell_quantity += orders[instrument]["shares"]
        sell_id.append(instrument)

shares_by_price = {}

price = 0
shares = 0 

for instrument in orders:
    price = orders[instrument]["price"]
    share = orders[instrument]["shares"]

    if price not in shares_by_price:
        shares_by_price[price] = share
    else:
        shares_by_price[price]+= share

print(shares_by_price)
