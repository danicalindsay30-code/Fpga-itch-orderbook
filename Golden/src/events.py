from dataclasses import dataclass

@dataclass
class ITCHEvent:
    stock_locate: int 
    tracking_number: int
    timestamp: int

    def displpay_header(self):
        return f"stock locate: {self.stock_locate}, tracking_number: {self.tracking_number}, timestamp: {self.timestamp}"

    @classmethod
    def from_bytes(cls,msg):
        stock_locate = int.from_bytes(msg[1:3],"big")
        tracking_number =  int.from_bytes(msg[3:5],"big")
        timestamp = int.from_bytes(msg[5:11],"big")

@dataclass
class AddOrder(ITCHEvent):
    order_ref : int 
    side : str
    shares: int
    stock : int
    price: int

    @classmethod
    def from_bytes(cls, msg):
        order_ref = int.from_bytes(msg[11:19])
        side = chr(msg[19:20])
        shares = int.from_bytes(msg[20:24])
        stock = int.from_bytes(msg[24:32])
        price = int.from_bytes(msg[32:36])


@dataclass
class AddOrder_MPID(ITCHEvent, AddOrder):
    attribution: str

    @classmethod
    def from_bytes(cls, msg):
        attribution = chr(msg[36:40])

@dataclass
class OrderExecuted(ITCHEvent):
    order_ref: int
    executed_shares: int
    matched_num: int

    @classmethod 
    def from_bytes(cls, msg):
        order_ref = int.from_bytes(msg[11:19])
        executed_shares = int.from_bytes(msg[19:23])
        matched_num =  int.from_bytes(msg[23:31])

@dataclass
class OrderEcexuted_Price(ITCHEvent,OrderExecuted ):
    printable: str

    @classmethod 
    def from_bytes(cls,msg):
        printable = chr(msg[31:32])


@dataclass
class OrderCancel(ITCHEvent):
    order_ref: int
    cancelled_shares: int

    @classmethod
    def from_bytes(cls,msg):
        order_ref = int.from_bytes(msg[11:19])
        cancelled_shares = int.from_bytes(msg[19:23])

@dataclass
class OrderDelete(ITCHEvent):
    order_ref: int

    @classmethod
    def from_bytes(cls, msg):
        order_ref = int.from_bytes(msg[11:19])

@dataclass
class OrderReplace(ITCHEvent):
    order_ref : int
    new_ref: int
    shares: int
    price: int

    @classmethod
    def from_bytes(cls, msg):
        order_ref = int.from_bytes(msg[11:19])
        new_ref = int.from_bytes(msg[19:27])
        shares = int.from_bytes(msg[27:31])
        price = int.from_bytes(msg[31:35])

@dataclass
class SystemEvent(ITCHEvent):
    event_code: int

    @classmethod
    def from_bytes(cls,msg):
        event_code = int.from_bytes(msg[11:12])

@dataclass
class StockDirectory(ITCHEvent):
    


