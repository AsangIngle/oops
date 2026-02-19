class Atm():
    def __init__(self): #its a constructor
        self.__pin=''
        self.__balance=0
        self.__menu()
        #print('hello')
    def get_pin(self):
        print(self.__pin)
        return self.__pin
    def set_pin(self,new_pin): 
        self.__pin=new_pin
        print('pin changed')
        
    def __menu(self):
        user_input=input('''how would you like to procied
                         1.enter 1 to create pin
                         2.enter 2 to deposit
                         3.enter 3 to check balance
                         4.enter 4 to withdraw
                         5.enter 5 to exit  ''')
        if user_input=='1':
            print('create pin')
            self.creat_pin()
            self.__menu()
        elif user_input=='2':
            print('deposit')
            self.deposit()
            self.__menu()
        elif user_input=='3':
            print('check balance')
            self.check_balance()
            self.__menu()
        elif user_input=='4':
            print('withdraw')
            self.withdraw()
            self.__menu()
        else:
            print('exit')
            self.exit()
    def creat_pin(self):
        self.__pin=input('enter pin')
        print(f'users pin is', self.__pin)
    def deposit(self):
        temp=input('Enter your pin ')
        if temp==self.__pin:
            amount=input('the amout you want to deposit')
            print(f'the amout {amount} is deposited succesfully')
            self.__balance+=float(amount)
        else:
            print('the pin is incorrect ')
            
    def check_balance(self):
        temp=input('Enter the pin ')
        if temp==self.__pin:
            print(f'your balance is {self.__balance}')
        else:
            print('wrong password ,re enter the right one ')
            
    def withdraw(self):
        temp=input('Enter the pin ')
        if temp==self.__pin:
            withdraw_amount=input('Enter the amout you want to withdraw ')
            if withdraw_amount<=self.__balance:
                self.__balance=self.__balance-float(withdraw_amount)
            else:
                print('Not sufficient balance ')
                
        else:
            print('wrong')
    def exit(self):
        pass
    
    
        
a=Atm()
a.get_pin()