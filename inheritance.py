class User:
    
    def login(self):
        print('login')
    def register(self):
        print('registor')
        
class Student(User):
    
    def enroll(self):
        print('enrole')
        
    def review(self):
        print('Review')
        
stu1=Student()
stu1.enroll()
stu1.login()
stu1.register()
stu1.review()