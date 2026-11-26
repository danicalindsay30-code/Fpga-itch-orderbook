def highest_price(prices):
     prices.sort()
     length = len(prices)
     
     return f"The highest value is:{prices[length -1]} " 


if __name__ == "__main__":
     print(highest_price([2,78,999,1092,8,388,0]))
    
