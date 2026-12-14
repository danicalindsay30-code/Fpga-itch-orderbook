
def stock_filter(messages, requested_stocks):

    """Jobs: keep only messages from file_reader and requested tickers.
    Input: raw message bytes from file reader and requested tickers.
    Output: messages for requested tickers and S messages.
    """

    requested_stocks = set(requested_stocks)

    # ticker -> stock locate
    requested_stock_locates = {}

    # set for fast stock locate 
    requested_locate_set = set()

    seen_stock_directory = False
    directory_checked = False

    for msg in messages:

        msg_typ = chr(msg[0])
        stock_locate = int.from_bytes(msg[1:3], "big")

        if msg_typ == "R":

            seen_stock_directory = True

            ticker = msg[11:19].decode("ascii").rstrip()

            if ticker in requested_stocks:

                if ticker in requested_stock_locates:
                    if stock_locate != requested_stock_locates[ticker]:
                        raise ValueError(
                            f"Conflicting stock locate ID for {ticker}"
                        )

                else:
                    requested_stock_locates[ticker] = stock_locate
                    requested_locate_set.add(stock_locate)

                yield msg

        else:
            if msg_typ == "S" and chr(msg[11]) == "S":

                # stock directory section has finished
                if seen_stock_directory and not directory_checked:

                    missing = requested_stocks - requested_stock_locates.keys()

                    if missing:
                        raise ValueError(
                            f"Requested stocks never found: {sorted(missing)}"
                        )

                    directory_checked = True
                yield msg

            elif msg_typ == "S":
                yield msg

            elif stock_locate in requested_locate_set:
                yield msg

    #  no non-R message
    missing = requested_stocks - requested_stock_locates.keys()

    if missing:
        raise ValueError(
            f"Requested stocks never found: {sorted(missing)}"
        )
