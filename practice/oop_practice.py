#python object-oriented programming 
class Employee:
    #class variable
    num_of_emps = 0
    raise_amount = 1.04

    def __init__(self,first, last, pay):#set for each instance of the employee we create 
        #this runs everytime we instantiate/ initialise something 
        #all attributes of the class
        self.first = first
        self.last = last
        self.pay = pay
        self.email = first + "." + last + "@company.com"
        Employee.num_of_emps +=1

    #Ccreate a method 
    def fullname(self):
        return f"{self.first} {self.last}" 
    def apply_raise(self):
        self.pay = int(self.pay * self.raise_amount )

    @classmethod
    def set_raise_amt(cls,amount):

#class is a blueprint for creating instances

emp_1 = Employee("Danica","Lindsay",50000)
emp_2 = Employee("Test", "User",60000)






