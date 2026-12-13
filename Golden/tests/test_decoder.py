import pytest
from pathlib import Path
from dataclasses import astuple

from src.decoder import decoder

def test_good_a():
    msg_a  = bytes.fromhex("41 00 0D 00 00 1F 1A CE D9 F0 00 00 00 00 00 00 00 00 65 42 00 00 00 64 41 41 50 4C 20 20 20 20 00 01 86 A0")
    event_a = decoder(msg_a)
    expected = (13, 0,34200000000000,101,"B",100,"AAPL",100000)
    assert astuple(event_a) == expected 

def test_short_a():
    msg_short = bytes.fromhex("41 00 0D 00 00 1F 1A CE D9 F0 00 00 00 00 00 00 00 00 65 42 00 00 00 64 41 41 50 4C 20 20 20 20 00 01 86")
    with pytest.raises(ValueError):
        decoder(msg_short )

def test_unkown_p():
    msg_p = bytes([ord("P")])
    expected = None
    assert decoder(msg_p) == expected

def test_unkown_j():
    msg_j = bytes([ord("J")])
    expected = None
    assert decoder(msg_j) == expected

def test_unrecognised():
    unrecognised_msg = bytes([ord("Z")])

    with pytest.raises(ValueError,match="Unrecognised message type"):
        decoder(unrecognised_msg)

