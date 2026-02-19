# class Phone:
#     def __init__(self,price,brand,camera):
#         print('inside phone constructor')
        
#         self.__price=price 
#         self.brand=brand
#         self.camera=camera 
        
#     def buy(self):
#         print('Buying a phone')
        
# class SmartPhone(Phone):
#     def buy(self):
#         print('Buying smartphone')
#         super().buy()
        
# s=SmartPhone(20000,'apple',12)
# s.buy() 

class Phone:
    
    def __init__(self,price,brand,camera):
        print('inside phone constructor')
        self.__price=price 
        self.brand=brand 
        self.camera=camera 
        
class SmartPhone(Phone):
    
    def __init__(self,price,brand,camera,os,ram):
        super().__init__(price,brand,camera)
        self.os=os
        self.ram=ram
        print('Inside smartphone constructor ')
        
s=SmartPhone(2000,'samsum',12,'androd',2)
print(s.os)
print(s.brand)