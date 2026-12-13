
import pytest

from src.stock_filter import stock_filter



def make_message(msg_type, stock_locate=0, ticker=None):

    msg = bytearray(19 if msg_type == "R" else 3)

    msg[0] = ord(msg_type)
    msg[1:3] = stock_locate.to_bytes(2, "big")

    if msg_type == "R":
        msg[11:19] = ticker.ljust(8).encode("ascii")

    return bytes(msg)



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
