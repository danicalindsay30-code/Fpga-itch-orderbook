def list_mod(quantities):
    first_quantity = quantities[0]
    last_qunatity = quantities[len(quantities)-1]
    print(f"The last value is {last_qunatity}and the first value is {first_quantity}")
    quantities.append(90)
    print(f"The lit with 90 added: {quantities}")
    quantities.remove(75)
    print(f"The values with 75 removed: {quantities}")
    quantities.sort()
    print(f"The values in ascending order {quantities}")
    total = 0 
    
    for value in quantities:
        total += value
    print(f"The total of the list is: {total}")



    return None

if __name__ == "__main__":
    list_mod([50, 120, 75, 200, 30])