# class Student():
#     #default constructor
#     def __init__(self):
#         pass

#     #parametrized constructor
#     def __init__(self, name,marks):
#         self.name = name
#         self.marks = marks
#         print("Adding new student in the database:")
    
# s1 = Student("Somya",89)
# print(s1.name)
# print(s1.marks)

# s2 = Student("Gun",78)
# print(s2.name)
# print(s2.marks)


#Methods = Functions
# class Student():
    
#     def __init__(self, name,marks):
#         self.name = name
#         self.marks = marks
    
#     def welcome(self):
#          print("Welcome student,",self.name)

#     def get_marks(self):
#         return self.marks
    
# s1 = Student("Somya",89)
# s1.welcome()
# print(s1.get_marks())



class ZomatoDriver:
    company = 'zomato pvt ltd'
    def __init__(self,name,email,ride):
        self.name = name
        self.email=email
        self.ride=ride

class ZomatoCustomer(ZomatoDriver):
    def __init__(self,x,y,z):
        self.name = x
        self.email=y
        self.ride=z

zd1 = ZomatoDriver('aman','amansharma@gmial.com',100)
print(zd1.company)
print("rides are:",zd1.ride)

zc1=ZomatoCustomer('somya','somya@gmail.com',100)
print(zc1.company)
print(zc1.ride)
    



