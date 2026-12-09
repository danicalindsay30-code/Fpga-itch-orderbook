class ITCHEvent:
    def __init__(self,stock_locate, tracking_number, timestamp):
        self.stock_locate = stock_locate
        self.tracking_number = tracking_number
        self.timestamp = timestamp

event1 = ITCHEvent(13,5,100)
event2 = ITCHEvent(32,6,893823)


event2.timestamp = 300
print(event1.timestamp)
print(event2.timestamp )
# a class provides a blueprints for the objects 
#an instance is an individual object created from a class
#self parameter refers to the current object of a class