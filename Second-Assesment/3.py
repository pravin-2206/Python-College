"""Implementation 3
Create a BankAccount class.
Requirements:
1. Create a constructor accepting account number, holder name and balance.
2. Make balance a private variable.
3. Create get_balance() to retrieve the balance.
4. Create set_balance() to update the balance.
5. Allow updates only if the balance is greater than or equal to zero.
6. Create an object and demonstrate both valid and invalid updates."""

class BankAccount:
        def __init__(self,Acc_no,Hol_name,balance):
                self.Acc_no=Acc_no
                self.Hol_name=Hol_name
                self.__balance=balance
                
        def get_balance(self):
                return self.__balance
        
        def set_balance(self,balance):
                if balance>=0:
                        self.__balance=balance
                else:
                        print("balance should be greater than zero")

b=BankAccount(101,'Pravin',1200)
print( "Available Balance : ",b.get_balance())           

b.set_balance(13000)
print("Update balance",b.get_balance())    

b.set_balance(-1300)
print("Less than 0 value ",b.get_balance()) 
           