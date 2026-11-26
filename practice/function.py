import price_high
import count_100
def practice(quantity_list):

    high = price_high.highest_price(quantity_list)
    count = count_100.count_large_order(quantity_list)

    return f"The highest price was {high} and the number of values greater than 100: {count}"
    



if __name__ =="__main__":
    print(practice([99,32839,3223,97232,13,3544,1022]))