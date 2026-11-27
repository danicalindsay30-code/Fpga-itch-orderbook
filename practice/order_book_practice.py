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
        if order_id in self.orders:
            return self.orders[order_id]
        else:
            print("Error: This order ID is not recognised ")

    def remove_order(self,order_id):
        if order_id in self.orders:
            self.orders.pop(order_id)
        else:
            print("Error: This order ID is not recognised ")

    def reduce_order(self,order_id, n ):
        if order_id in self.orders:
            if self.orders[order_id].shares >= n :
                self.orders[order_id].shares = self.orders[order_id].shares - n
            else:
                print("Error: Cannot reduce by more shares than the order contains.")
        else: 
            print("Error: This order ID is not recognised ")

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



order_list = [Order(101,"B",10100,50),Order(102,"B",10900,130),Order(103,"S",10000,80),
              Order(104, "B",8700,295),Order(105,"S",80110,40)]


Itch_OB = OrderBook()
for order in order_list:
    Itch_OB.add_order(order)

print(Itch_OB.get_order(103))
Itch_OB.reduce_order(102,10)
print(Itch_OB.get_order(102))
Itch_OB.remove_order(103)
print(Itch_OB)

