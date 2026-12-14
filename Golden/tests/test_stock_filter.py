
import pytest

from src.stock_filter import stock_filter



def make_message(msg_type, stock_locate=0, ticker=None, event_code="O"):

    if msg_type == "R":
        msg = bytearray(19)
    elif msg_type == "S":
        msg = bytearray(12)
    else:
        msg = bytearray(3)

    msg[0] = ord(msg_type)
    msg[1:3] = stock_locate.to_bytes(2, "big")

    if msg_type == "R":
        msg[11:19] = ticker.ljust(8).encode("ascii")

    elif msg_type == "S":
        msg[11] = ord(event_code)

    return bytes(msg)

def test_interleaved_directory_stock_found():

    messages = [
        make_message("R", ticker="AAPL"),
        make_message("H"),
        make_message("R", stock_locate=2, ticker="AMD"),
        make_message("S", event_code="S"),
        make_message("A", stock_locate=2),
    ]

    result = list(stock_filter(messages, {"AMD"}))

    expected = [
        messages[2],  # AMD directory message
        messages[3],  # System message (if your filter yields it)
        messages[4],  # AMD Add Order
    ]

    assert result == expected

def test_stock_missing():

    messages = [
        make_message("R", ticker="AAPL"),
        make_message("H"),
        make_message("S", event_code="S"),
    ]

    with pytest.raises(ValueError, match="never found"):
        list(stock_filter(messages, {"AMD"}))





def test_normal_filtering():

    messages = [
        make_message("R", 100, "AMD"),
        make_message("R", 200, "AAPL"),
        make_message("A", 100),
        make_message("A", 200),
        make_message("E", 100),
        make_message("S"),
        make_message("D", 200),
        make_message("X", 100),
    ]

    result = list(stock_filter(messages, {"AMD"}))

    expected = [
        messages[0],  # AMD R message
        messages[2],  # AMD A message
        messages[4],  # AMD E message
        messages[5],  # System message
        messages[7],  # AMD X message
    ]

    assert result == expected



def test_stock_not_found():

    messages = [
        make_message("R", 200, "AAPL"),
        make_message("A", 200),
    ]

    with pytest.raises(ValueError, match ="Requested stocks never found"):
        list(stock_filter(messages, {"AMD"}))



def test_conflicting_stock_locate():

    messages = [
        make_message("R", 100, "AMD"),
        make_message("R", 200, "AMD"),
    ]

    with pytest.raises(ValueError, match="Conflicting stock locate ID"):
        list(stock_filter(messages, {"AMD"}))



def test_repeated_stock_locate():

    messages = [
        make_message("R", 100, "AMD"),
        make_message("R", 100, "AMD"),
        make_message("A", 100),
    ]

    result = list(stock_filter(messages, {"AMD"}))

    assert result == messages


def test_system_messages():

    messages = [
        make_message("S"),
        make_message("R", 100, "AMD"),
        make_message("A", 100),
        make_message("S"),
        make_message("A", 200),
        make_message("S"),
    ]

    result = list(stock_filter(messages, {"AMD"}))

    expected = [
        messages[0],
        messages[1],
        messages[2],
        messages[3],
        messages[5],
    ]

    assert result == expected
