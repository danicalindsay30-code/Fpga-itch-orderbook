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
            print("Error: This Order ID is already in use.")


    def get_order(self,order_id):
        return self.orders[order_id]

    def remove_order(self,order_id):
        OrderBook.orders.pop(order_id)

    def reduce_order(self,order_id, n ):
        if self.orders[order_id].shares > n:
            self.orders[order_id].shares = self.orders[order_id].shares - n
        else:
            print("Error: Cannot reduce by more shares than the order contains.")

    def get_order_count(self):
        return len(self.orders.keys())

 

@dataclass

class Order:
    id : int
    side: str 
    price :int 
    shares: int

    def reduce_shares(self,n):
            if self.shares >= n:
                self.shares = self.shares - n
            else:
                print("Error: Cannot reduce by more shares than the order contains.")
    
    def is_empty(self):
        return True if self.shares == 0 else False

    def get_value(self):
        return self.shares * self.price

order_1 = Order(101,"B",10100,50)
order_2 = Order(102,"B",10900,130)
order_3 = Order(103,"S",10000,80)

print(order_1)

