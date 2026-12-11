from dataclasses import dataclass

@dataclass 
class ITCHEvent:
    stock_locate:int 
    tracking_number:int
    timestamp:int

    def display_header(self):
        return f"stock locate: {self.stock_locate}, tracking_number: {self.tracking_number}, timestamp: {self.timestamp}"
   
    #dont have an itchevent object yet, only raw byts
    #class method 1.receives the raw message 2. extract the header files
    #3.creates a new itchevent object 
    #4returns that object 
    @classmethod
    def from_bytes(cls,msg):
        stock_locate = int.from_bytes(msg[1:3],"big")
        tracking_number = int.from_bytes(msg[3:5],"big")
        timestamp = int.from_bytes(msg[5:11], "big")
        return cls(stock_locate, tracking_number,timestamp)


msg = bytes.fromhex(
    "41 00 0D 00 05 00 00 00 00 00 64"
)

event = ITCHEvent.from_bytes(msg)
print(event)