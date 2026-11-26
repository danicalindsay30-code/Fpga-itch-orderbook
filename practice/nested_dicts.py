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

for instrument in orders:
    print(f"The instrument ID: {instrument}\nThe instrument price is:{orders[instrument]["price"]}")