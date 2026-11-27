from dataclasses import dataclass 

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
