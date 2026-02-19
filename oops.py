#To map with real world scenarios, we started using objects in code.
#This is called object oriented projgramming.

#to reduce redundancy and to increase reusability
#class is a blue-print to creat an object

# class Student:
#     name="asang"
    
# s1=Student()
# s1.name='atewt'
# print(s1.name)

class Car:
    color='blue'
    brand='mercedes'
    
car1=Car()
print(car1.color)

# Constructor
# All classes have function called __init__(), which is always executed when the class is being initiated.IndentationError

#creating class
# class Student:
#     #default constructors
#     # def __init__(self):
#     #     print('adding only new data')
        
#     #parameterized constructores
#     college_name="IIITN"
#     def __init__(self,fullname): #self-> referencing the class's object
        
#         self.name=fullname
#         self.rolenumber=None
#         print('adding new student')
#         print(self)

        
# s1=Student('asang')  #the data stored in variables called attributes
# print(s1)
# print(s1.college_name)
#that constructor will be iniatialized which matches the parameters 


#Attributes
# 1.class attributes --college name could be same for all students
# 2.instance attributes-->self.names,self.marks -->means every objects have different naems and marks

# object attribute priority>class atribute

#methods-->function inside a class


# class Student:
#     def __init__(self,name,marks):
#         self.name=name
#         self.marks=marks
        
#     def hello(self):
#         print('Hello zfgrgrgrd',self.name)
        
#     def get_marks(self):
#         return self.marks
        
# s1=Student('ati',43)
# s1.hello()
# print(s1.get_marks())


# class Student:
#     def __init__(self,name,marks):
#         self.name=name
#         self.marks=marks
        
#     def avg(self):
#         total=0
#         [total:=total+i for i in self.marks]
#         return total/len(self.marks)
    
#     def avg2(self):
#         total=sum(self.marks)
#         return total/len(self.marks)
    
# s1=Student('aty',[12,434,54])
# print(s1.avg())       
# print(s1.avg2())    

#static methods

# methods that dont use the self parameters(work at class level)

# class Student:
#     @staticmethod #decorator
#     def college():
#         print('ABC College')
#     def __init__(self,name,marks):
#         self.name=name
#         self.marks=marks
#     def avg(self):
#         total=sum(self.marks)
#         return total/len(self.marks)
    
# s1=Student('ati',[23,43,44])
# print(s1.avg())
# print(s1.college())

# Decorators allow us to wrap onother function inorder to extend
# the behaviour of the wrapped function,without permanently modifying it
        
        
#Abstraction
#Hiding the implementation details of a class and only showing the essential features to the use

class Car:
    def __init__(self):
        self.accelerator=False
        self.brk=False
        self.clutch=False
        
    def start(self):
        self.clutch=True
        self.accelerator=True
        print('Car started and the para are',self.clutch,self.accelerator)

c=Car()
c.start()
#Encapsulation ->wrapping data and functions into a single unit (object)

# ------------------------------
# |   data+ function            |  <---capsule
# ------------------------------


