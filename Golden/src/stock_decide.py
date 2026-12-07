from file_reader import reader
from itertools import islice
import time
import csv


def count_stock_messages(FilePath):
    start = time.perf_counter()

    message_types = {"A", "F", "E", "C", "X", "D", "U"}

    stocks = {}  # Stock Locate -> Ticker
    count = {}   # Stock Locate -> Message Count

    msg_stream = islice(reader(FilePath), 1_000_000)

    for msg in msg_stream:
        msg_type = chr(msg[0])
        stock_locate = int.from_bytes(msg[1:3], byteorder="big")

        if msg_type == "R":
            stock_ticker = msg[11:19].decode("ascii").rstrip()

            stocks[stock_locate] = stock_ticker
            count[stock_locate] = 0

        elif msg_type in message_types:
            if stock_locate in stocks:
                count[stock_locate] += 1

    with open("stock_counts.csv", "w", newline="") as f:
        writer = csv.writer(f)
        writer.writerow(["Stock Locate", "Ticker", "Message Count"])

        for locate, ticker in stocks.items():
            writer.writerow([locate, ticker, count[locate]])

    end = time.perf_counter()

    print(f"Processing time: {end - start:.3f} seconds")