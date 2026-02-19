# #method overwriding-->polymorphisum
# class Phone:
#     def __init__(self,price,brand,camera):
        
#         print('inside phone constructor')
#         self.__price=price 
#         self.brand=brand 
#         self.camera=camera
        
#     def buy(self):
        
#         print('Buying phone')
# class SmartPhone(Phone):
#     def buy(self):
#         print('Buying a smartphone')
        
# s=SmartPhone(2000,'apple',12)
# s.buy()

#2.method over loding->same method is used in different types


# class Geometry:
#     def area(self,radi):
#         return 3.14*radi*radi 
    
#     def area(self,l,b):
#         return l*b 
    
# obj=Geometry()
# print(obj.area(3))  _>this doesnt work bez ,in python same function name is not used 

#but but but
# class Geometry:
    
#     def area(self,a,b=0):
#         if b==0:
#             print('cicle',3.14*a*b)
#         else:
#             print('rect',a*b)
# obj=Geometry()
# obj.area(2,3)
# obj.area(2)


#operator overloading
from fractions import Fraction 

x=Fraction(3,4)
y=Fraction(5,6)
print(x+y)