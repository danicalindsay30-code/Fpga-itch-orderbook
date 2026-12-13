
from dataclasses import dataclass
from dataclasses import astuple


@dataclass
class ITCHEvent:
    stock_locate: int
    tracking_number: int
    timestamp: int

    def display_header(self):
        return f"stock locate: {self.stock_locate}, tracking_number: {self.tracking_number}, timestamp: {self.timestamp}"

    @classmethod
    def parse_header(cls, msg):
        stock_locate = int.from_bytes(msg[1:3], "big")
        tracking_number = int.from_bytes(msg[3:5], "big")
        timestamp = int.from_bytes(msg[5:11], "big")

        return stock_locate, tracking_number, timestamp

    @classmethod
    def from_bytes(cls, msg):
        return cls(*cls.parse_header(msg))


@dataclass
class AddOrder(ITCHEvent):
    order_ref: int
    side: str
    shares: int
    stock: str
    price: int

    @classmethod
    def from_bytes(cls, msg):
        header = cls.parse_header(msg)

        order_ref = int.from_bytes(msg[11:19], "big")
        side = chr(msg[19])
        shares = int.from_bytes(msg[20:24], "big")
        stock = msg[24:32].decode("ascii").rstrip()
        price = int.from_bytes(msg[32:36], "big")

        return cls(*header, order_ref, side, shares, stock, price)


@dataclass
class AddOrderMPID(AddOrder):
    attribution: str

    @classmethod
    def from_bytes(cls, msg):
        header = cls.parse_header(msg)

        order_ref = int.from_bytes(msg[11:19], "big")
        side = chr(msg[19])
        shares = int.from_bytes(msg[20:24], "big")
        stock = msg[24:32].decode("ascii").rstrip()
        price = int.from_bytes(msg[32:36], "big")
        attribution = msg[36:40].decode("ascii")

        return cls(*header, order_ref, side, shares, stock, price, attribution)


@dataclass
class OrderExecuted(ITCHEvent):
    order_ref: int
    executed_shares: int
    matched_num: int

    @classmethod
    def from_bytes(cls, msg):
        header = cls.parse_header(msg)

        order_ref = int.from_bytes(msg[11:19], "big")
        executed_shares = int.from_bytes(msg[19:23], "big")
        matched_num = int.from_bytes(msg[23:31], "big")

        return cls(*header, order_ref, executed_shares, matched_num)


@dataclass
class OrderExecutedPrice(OrderExecuted):
    printable: str
    execution_price: int

    @classmethod
    def from_bytes(cls, msg):
        header = cls.parse_header(msg)

        order_ref = int.from_bytes(msg[11:19], "big")
        executed_shares = int.from_bytes(msg[19:23], "big")
        matched_num = int.from_bytes(msg[23:31], "big")
        printable = chr(msg[31])
        execution_price = int.from_bytes(msg[32:36], "big")

        return cls(*header, order_ref, executed_shares,
                   matched_num, printable, execution_price)


@dataclass
class OrderCancel(ITCHEvent):
    order_ref: int
    cancelled_shares: int

    @classmethod
    def from_bytes(cls, msg):
        header = cls.parse_header(msg)

        order_ref = int.from_bytes(msg[11:19], "big")
        cancelled_shares = int.from_bytes(msg[19:23], "big")

        return cls(*header, order_ref, cancelled_shares)


@dataclass
class OrderDelete(ITCHEvent):
    order_ref: int

    @classmethod
    def from_bytes(cls, msg):
        header = cls.parse_header(msg)

        order_ref = int.from_bytes(msg[11:19], "big")

        return cls(*header, order_ref)


@dataclass
class OrderReplace(ITCHEvent):
    order_ref: int
    new_ref: int
    shares: int
    price: int

    @classmethod
    def from_bytes(cls, msg):
        header = cls.parse_header(msg)

        order_ref = int.from_bytes(msg[11:19], "big")
        new_ref = int.from_bytes(msg[19:27], "big")
        shares = int.from_bytes(msg[27:31], "big")
        price = int.from_bytes(msg[31:35], "big")

        return cls(*header, order_ref, new_ref, shares, price)


@dataclass
class SystemEvent(ITCHEvent):
    event_code: str

    @classmethod
    def from_bytes(cls, msg):
        header = cls.parse_header(msg)

        event_code = chr(msg[11])

        return cls(*header, event_code)


@dataclass
class StockDirectory(ITCHEvent):
    stock_ticker: str

    @classmethod
    def from_bytes(cls, msg):
        header = cls.parse_header(msg)

        stock_ticker = msg[11:19].decode("ascii").rstrip()

        return cls(*header, stock_ticker)

test = AddOrder.from_bytes(bytes.fromhex("41 00 0D 00 00 1F 1A CE D9 F0 00 00 00 00 00 00 00 00 65 42 00 00 00 64 41 41 50 4C 20 20 20 20 00 01 86 A0"))

check = (13, 0,34200000000000,101,"B",100,"AAPL",100000)
if astuple(test) == check:
    print("yes")
else:
    print("no ")