class Order:
    #creates an order class 
    def __init__(self, id,side,price,shares):
        ##the initialisation creates the attributes of the class
        ##self refers to each instantiated object of the class
        self.id = id
        self.side = side
        self.price = price 
        self.shares = shares
        
    #creating methods
    def __str__(self):#uses a method to retrieve the attributes belonging to each individual object 
        return f"ID: {self.id}, Side: {self.side}, Price: {self.price}, Shares: {self.shares}"


order_1 = Order(101,"B",10100,50)
order_2 = Order(102,"B",10900,130)
order_3 = Order(103,"S",10000,80)

print(order_1)
print(order_2)
print(order_3)

order_1.shares = 10
print(order_1.shares)


