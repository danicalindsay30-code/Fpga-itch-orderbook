
import pytest
from pathlib import Path

def test_actual_nasdaq_file():

    data_file = (
        Path(__file__).resolve().parents[2]
        / "data"
        / "01302020.NASDAQ_ITCH50.gz"
    )

    expected = bytes.fromhex("53 0000 0000 09F649C80CD3 4E")

    messages = reader(data_file)

    assert next(messages) == expected
import gzip

from src.file_reader import reader


# 1. NORMAL FILE: multiple messages followed by end marker
def test_normal_file(tmp_path):

    test_file = tmp_path / "test.gz"

    with gzip.open(test_file, "wb") as f:
        f.write(b"\x00\x05")  # Length = 5
        f.write(b"hello")

        f.write(b"\x00\x02")  # Length = 2
        f.write(b"to")

        f.write(b"\x00\x04")  # Length = 4
        f.write(b"you!")

        f.write(b"\x00\x00")  # End marker

    result = list(reader(test_file))

    assert result == [b"hello", b"to", b"you!"]


# 2. MESSAGE CUT SHORT: prefix says 5 bytes, only 3 supplied
def test_short_message(tmp_path):

    test_file = tmp_path / "test.gz"

    with gzip.open(test_file, "wb") as f:
        f.write(b"\x00\x05")
        f.write(b"abc")

    with pytest.raises(ValueError, match="Message not fetched correctly"):
        list(reader(test_file))


# 3. FILE ENDS WITHOUT END MARKER
# The valid message is yielded before the error occurs.
def test_missing_end_marker(tmp_path):

    test_file = tmp_path / "test.gz"

    with gzip.open(test_file, "wb") as f:
        f.write(b"\x00\x02")
        f.write(b"to")

    messages = reader(test_file)

    # First message should be successfully yielded
    assert next(messages) == b"to"

    # Next attempt to read a message should raise an error
    with pytest.raises(ValueError, match="File ended without end marker"):
        next(messages)


# 4. FILE ENDS HALFWAY THROUGH A LENGTH PREFIX
def test_short_prefix(tmp_path):

    test_file = tmp_path / "test.gz"

    with gzip.open(test_file, "wb") as f:
        f.write(b"\x00")  # Only one byte of a two-byte prefix

    with pytest.raises(ValueError, match="Truncated error"):
        list(reader(test_file))


# 5. EMPTY FILE
def test_empty_file(tmp_path):

    test_file = tmp_path / "test.gz"

    with gzip.open(test_file, "wb") as f:
        pass

    with pytest.raises(ValueError, match="File ended without end marker"):
        list(reader(test_file))


# 6. FILE CONTAINS ONLY AN END MARKER
def test_only_end_marker(tmp_path):

    test_file = tmp_path / "test.gz"

    with gzip.open(test_file, "wb") as f:
        f.write(b"\x00\x00")

    result = list(reader(test_file))

    assert result == []


# 7. REAL ITCH MESSAGE: test the first message from your dataset
from pathlib import Path

def test_actual_nasdaq_file():

    data_file = (
        Path(__file__).resolve().parents[2]
        / "data"
        / "01302020.NASDAQ_ITCH50.gz"
    )

    expected = bytes.fromhex("53 0000 0000 09F649C80CD3 4F")

    messages = reader(data_file)

    assert next(messages) == expected
