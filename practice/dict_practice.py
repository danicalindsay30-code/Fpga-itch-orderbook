def dict_practice(dictionary):
    print(f"The value at key 102 is: {dictionary[102]}")
    dictionary[101] = 80
    return dictionary


if __name__ == "__main__":
   orders = {
    101: 50,
    102: 120,
    103: 75,
    104: 200
}
   print(f"{dict_practice(orders)}")
   orders.pop(103)
   print(f"{dict_practice(orders)}")
   key_list = orders.keys
   print(f"{key_list}")

