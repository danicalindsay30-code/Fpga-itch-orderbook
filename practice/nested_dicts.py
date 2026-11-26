orders = {
    101: {"side": "B", "price": 10100, "shares": 50},
    102: {"side": "S", "price": 10200, "shares": 100},
    103: {"side": "B", "price": 10050, "shares": 75}
}

print(orders[101]["side"])
print (orders[102]["price"])
orders[103]["shares"] = 120
print(orders)

orders[104] = {"side":"S", "price":10300,"shares":200}
print(orders)

buy_order_count = 0 
sell_order_count = 0
orders_75 = []
total_shares = 0

for instrument in orders:
    print(f"The instrument ID: {instrument}\nThe instrument price is:{orders[instrument]["price"]}")
    if orders[instrument]["side"] == "B":
        buy_order_count += 1
    else:
        sell_order_count += 1

for instrument in orders:
    total_shares += orders[instrument]["shares"]
    if orders[instrument]["shares"] > 75:
        orders_75.append(instrument)

print(f"The buy count: {buy_order_count}\nThe sell count: {sell_order_count}\norders over 75:{orders_75}\nTotal shares: {total_shares}")
    



