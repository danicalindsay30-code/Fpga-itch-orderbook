class ITCHEvent:
    def __init__(self, stock_locate, tracking_number, timestamp):
        self.stock_locate = stock_locate
        self.tracking_number = tracking_number
        self.timestamp = timestamp


class AddOrder(ITCHEvent):
    def __init__(self, stock_locate, tracking_number, timestamp,
                 order_reference, side, shares, stock, price):

        super().__init__(stock_locate, tracking_number, timestamp)

        self.order_reference = order_reference
        self.side = side
        self.shares = shares
        self.stock = stock
        self.price = price

    def display_order(self):
        print(self.stock_locate)
        print(self.timestamp)
        print(self.order_reference)
        print(self.price)

add = AddOrder(100,5,1000,12345,"B",200,"AMD","1500000")

# a class provides a blueprints for the objects 
#an instance is an individual object created from a class
#self parameter refers to the current object of a class

#dataclasses are  a spreial type of python class that automatically generates some standard methods for you
from dataclasses import dataclass

@dataclass
class ITCHEvent:
    stock_locate:int 
    tracking_number:int
    timestamp:int 
    ##python automatically generates an __Init__ method for you 

@dataclass
class ADDOrder(ITCHEvent):
    order_ref: int
    side:str
    shares:int
    stock:str
    price:int 