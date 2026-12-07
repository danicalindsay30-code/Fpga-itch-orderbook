
from file_reader import reader
import time
import csv


def format_timestamp(msg):
    timestamp_ns = int.from_bytes(msg[5:11], "big")

    seconds, nanoseconds = divmod(timestamp_ns, 1_000_000_000)

    hours = seconds // 3600
    minutes = (seconds % 3600) // 60
    secs = seconds % 60

    return f"{hours:02}:{minutes:02}:{secs:02}.{nanoseconds:09}"


def count_stock_messages(file_path):

    start = time.perf_counter()

    message_types = {"A", "F", "E", "C", "X", "D", "U"}

    stocks = {}          # Stock Locate -> Ticker
    count = {}           # Stock Locate -> Message Count
    typ_msg_count = {}   # Message Type -> Message Count

    msg_cnt = 0
    repeat_R = 0

    first_msg = None
    last_msg = None

    for msg in reader(file_path, require_end_marker=False):

        msg_cnt += 1

        msg_type = chr(msg[0])
        stock_locate = int.from_bytes(msg[1:3], "big")

        if first_msg is None:
            first_msg = msg

        last_msg = msg

  
        typ_msg_count[msg_type] = typ_msg_count.get(msg_type, 0) + 1

        # Stock Directory message
        if msg_type == "R":

            stock_ticker = msg[11:19].decode("ascii").rstrip()

            if stock_locate in stocks:

                if stocks[stock_locate] != stock_ticker:
                    raise ValueError(
                        f"Duplicate Stock Locate found:\n"
                        f"Stock Locate: {stock_locate}\n"
                        f"Tickers: current - {stock_ticker}, "
                        f"stored - {stocks[stock_locate]}"
                    )

                else:
                    repeat_R += 1

            stocks[stock_locate] = stock_ticker

            if stock_locate not in count:
                count[stock_locate] = 0

        elif msg_type in message_types:

            if stock_locate not in stocks:
                raise ValueError(
                    f"Unknown Stock Locate ID: {stock_locate}, "
                    f"message type: {msg_type}"
                )

            count[stock_locate] += 1

    if last_msg is None:
        raise ValueError("File contains no messages")

    if chr(last_msg[0]) != "S" or last_msg[11:12] != b"C":
        raise ValueError("File does not end with System Event C")

    first_timestamp = format_timestamp(first_msg)
    last_timestamp = format_timestamp(last_msg)

  
    sorted_counts = sorted(
        count.items(),
        key=lambda item: item[1],
        reverse=True
    )

    with open("stock_counts_20200130_full.csv", "w", newline="") as f:

        writer = csv.writer(f)

        writer.writerow(["Stock Locate", "Ticker", "Message Count"])

        for locate, total in sorted_counts:
            writer.writerow([locate, stocks[locate], total])

    end = time.perf_counter()
    processing_time = end - start


    summary = [
        "--- Processing Summary ---",
        f"Total messages: {msg_cnt:,}",
        f"Stocks found: {len(stocks):,}",
        f"Repeat R messages: {repeat_R:,}",
        f"First timestamp: {first_timestamp}",
        f"Last timestamp: {last_timestamp}",
        f"Processing time: {processing_time:.3f} seconds",
        "",
        "--- Message Type Counts ---"
    ]

    for msg_type, total in sorted(typ_msg_count.items()):
        summary.append(f"{msg_type}: {total:,}")

  
    print("\n".join(summary))


    with open("processing_summary_20200130.txt", "w") as f:
        f.write("\n".join(summary))


if __name__ == "__main__":
    count_stock_messages(
        "C:/dev/Fpga-itch-orderbook/data/01302020.NASDAQ_ITCH50.gz"
    )
