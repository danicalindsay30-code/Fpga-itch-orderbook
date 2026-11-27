class Order:
    #creates an order class 
    def __init__(self, id,side,price,shares):
        ##the initialisation creates the attributes of the class
        ##self refers to each instantiated object of the class
        self.id = id
        self.side = side
        self.price = price 
        self.shares = shares

    def __str__(self):#uses a method to retrieve the attributes belonging to each individual object 
        return f"ID: {self.id}, Side: {self.side}, Price: {self.price}, Shares: {self.shares}"

    def display_order(self):
        print(f"ID: {self.id}, Side: {self.side}, Price: {self.price}, Shares: {self.shares}")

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

order_1.reduce_shares(100)
print(order_1)
order_1.reduce_shares(50)
print(order_1)
print(order_1.is_empty())



