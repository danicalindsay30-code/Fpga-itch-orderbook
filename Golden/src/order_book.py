from dataclasses import dataclass,field

@dataclass 
class OrderBook:
    orders: dict = field(default_factory = dict)
        #initialise an empty dictionary 
    seen_order_ids :set =  field(default_factory = set)
        #track IDs that have already appeared during the traidng day

    def add_order(self, order):
            #check that orderID not in the current book and seen 
            if order.id not in self.orders and order.id not in self.seen_order_ids:
                self.orders[order.id] = order
                self.seen_order_ids.add(order.id)
            else:
                raise ValueError("Error: This Order ID is already in use.")
    
    def get_order(self,order_id):
        if order_id in self.orders:
            return self.orders[order_id]
        else:
            raise ValueError("Error: This order ID is not recognised ")

    def remove_order(self,order_id):
        if order_id in self.orders:
            return self.orders.pop(order_id)
        else:
            raise ValueError("Error: This order ID is not recognised ")

    def reduce_order(self,order_id, n ):
        if order_id in self.orders:
            if self.orders[order_id].shares >= n :
                self.orders[order_id].shares = self.orders[order_id].shares - n
            elif self.orders[order_id].shares == n:
                self.remove_order(order_id) 
            else:
                raise ValueError("Error: Cannot reduce by more shares than the order contains.")
        else: 
            print("Error: This order ID is not recognised ")

    def get_order_count(self):
        return len(self.orders.keys())

@dataclass

class Order:
    id : int # order ref number
    stock_locate : int
    side: str 
    price :int 
    shares: int

    def reduce_shares(self,n):
            if self.shares >= n:
                self.shares = self.shares - n
            else:
                raise ValueError("Error: Cannot reduce by more shares than the order contains.")
    
    def is_empty(self):
        return True if self.shares == 0 else False

    def get_value(self):
        return self.shares * self.price

