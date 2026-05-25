'''abstrcation:
its is a feature of oop , where we hide the unwanted detail from the user
abstraction method are those method which are not implemented
we use @abstractmethod

They are decalared inside a class => abstract class

to create abstract class we need to inherit abstract base class (ABC(abstract base class))
'''

from abc import ABC , abstractmethod

class RBI(ABC): #ABC(abstract base class) , RBI is abstract class
    @abstractmethod     # use as a decorator
    def interest_rate(self):
        pass

class HDFC(RBI):
    def interest_rate(self):
        print("hdfc has 6%")

'''
Learning Assignment
static methods 
instance method 
class methods'''
'''
Instance method: method that works on object data using self.
Class method: method that works on class data using cls.
Static method: method that works independently without self or cls.'''

from abc import ABC , abstractmethod
class Rbi(ABC): # rbi will be abstract class
    @abstractmethod
    def intrest_rate(self):# is a abstract method = > which is not implemented
        pass

    def display(info):
        print("guideline of rbi")
    
class Sbi(Rbi):
    name = 'Sbi bank'
    def intrest_rate(self):
        print("Sbi give 10%")

sb1 = Sbi()
sb1.intrest_rate()
sb1.display()
