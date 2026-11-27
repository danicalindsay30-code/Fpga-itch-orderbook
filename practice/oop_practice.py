#python object-oriented programming 
class Employee:
    pass
#class is a blueprint for creating instances

emp_1 = Employee()
emp_2 = Employee()

emp_1.first = "Danica"
emp_1.last = "Lindsay"
emp_1.email = "Danica.lindsay@company.com"
emp_1.pay = 50000

emp_2.first = "Test"
emp_2.last = "User"
emp_2.email = "Test.User@company.com"
emp_2.pay = 60000

print(emp_1.email)
print(emp_2.email)
