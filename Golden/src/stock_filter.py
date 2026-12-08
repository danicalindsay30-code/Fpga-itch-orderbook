def stock_filter(messages, requested_stock):
    
    """Jobs: keep only messages from file_reaser and a requested ticker
    input: raw message bytes from file reader and a requested ticker
    Outputs: messages for the requested ticker
    How: on an R message, extrtact the ticker from  bytes 11-18,
    remove trailing spaces and compare with requested ticker if match,
    remember stock locate id from bytes 1-2,
    keep S messages for market hours makers 
    """
    requested_stock_locate = 0
    found = 0 #found flag
    for msg in messages:
        msg_typ = chr(msg[0])
        stock_locate = int.from_bytes(msg[1:3])
        if msg_typ == "R":
            ticker = msg[11:19].decode("ascii").rstrip()
            if ticker == requested_stock and found == 0:
                requested_stock_locate = stock_locate
                found = 1 
                yield msg
            elif ticker == requested_stock and found == 1:
                if stock_locate == requested_stock_locate:
                    
        elif msg_typ == "S":
            yield msg
        else:
            if stock_locate in stock_locates:
                yield msg
    if found == 0:
        raise ValueError("Requested stock locate never found")


