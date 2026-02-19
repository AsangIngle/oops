# class Customer:
#     def __init__(self,name):
#         self.name=name 
 
# def greet(customer):
#     print('Hello',customer.name)  
    
    
         
# cust=Customer('Asang')
# greet(cust)

class Customer:
    
    def __init__(self,name):
        self.name=name 
        
def greet(customer):
    customer.name='Nitish'
    print(customer.name)
    
cust=Customer('Asang')
greet(cust)
print(cust.name)
    