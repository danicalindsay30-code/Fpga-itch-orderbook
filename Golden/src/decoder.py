from dataclasses import dataclass

@dataclass
class ITCHEvent:
    ## same 11 byte header in all messages assigned as attributes
    stock_locate : int
    tracking_number: int 
    timestamp: int

    @classmethod
    def decode_header(cls,msg):
        stock_locate = int.from_bytes(msg[1:3],"big")
        tracking_number = int.from_bytes(msg[3:5],"big")
        timestamp = int.from_bytes(msg[5:11],"big")
