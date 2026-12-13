
import src.events as events

EVENT_CLASSES = {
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

EVENTS_LEN = {
    "A": 36,
    "F": 40,
    "E": 31,
    "C": 36,
    "X": 23,
    "D": 19,
    "U": 35,
    "S": 12,
    "R": 39
}

EVENTS_SKIP = {"P", "H", "I", "L", "Y", "Q", "B", "V","j", "K"}


def decoder(msg, message_number=None):
    """Purpose: "Turns message bytes into a named event
       Input: BYtes of one message, position of message in the file 
       output: An event object with the fields from the spec"""

    msg_type = chr(msg[0])
    timestamp = int.from_bytes(msg[5:11],"big")

    

    if msg_type in EVENT_CLASSES:

        expected_len = EVENTS_LEN[msg_type]
        actual_len = len(msg)

        if actual_len != expected_len:
            context = []
            if message_number is not None:
                context.append(f"message #{message_number}")
                context.append(f"timestamp={timestamp}")
            
            location = f" ({', '.join(context)})" if context else ""
            raise ValueError(
                f"Invalid message length for type {msg_type!r}: "
                f"expected {expected_len} bytes, got {actual_len} bytes"
                f"{location}"
            )

        return EVENT_CLASSES[msg_type].from_bytes(msg)

    elif msg_type in EVENTS_SKIP:
        return None

    else:
        context = []
        if message_number is not None:
            context.append(f"message #{message_number}")
        if timestamp is not None:
            context.append(f"timestamp={timestamp}")
    
            location = f" ({', '.join(context)})" if context else ""
        raise ValueError(
            f"Unrecognised message type: {msg_type!r} "
            f"(raw byte: 0x{msg[0]:02X}){location}"
        )
