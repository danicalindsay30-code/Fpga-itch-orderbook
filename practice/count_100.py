def count_large_order(quantities):
    count = 0
    for value in quantities:
        if value >100:
            count += 1
    return count

if __name__ == "__main__":
   print(count_large_order([50, 120, 75, 200, 30]))

