import events 

def decoder(msg):

    event_classes = {
    "A": events.AddOrder,
    "F": events.AddOrderMPID,
    "E": events.OrderExecuted,
    "C": events.OrderExecutedPrice,
    "X": events.OrderCancel,
    "D": events.OrderDelete,
    "U": events.OrderReplace,
    "S": events.SystemEvent,
    "R": events.StockDirectory
}

    msg_type = chr(msg[0])

    if msg_type in event_classes:
        event = event_classes[msg_type].from_bytes(msg)
        return event
    else 


