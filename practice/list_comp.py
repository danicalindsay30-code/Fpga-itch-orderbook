prices = [10000, 10100, 9900, 10200, 9800]
prices_10000 = []
str_price = []
double_price = []
for price in prices:
    str_price.append(str(price))
    if price > 10000:
        prices_10000.append(price)
    double_price.append(price*2)
    

print(str_price)
print(prices_10000)
print(double_price)
print(prices)
prices.sort(reverse=True)
print(prices)
