class Book:
        def __init__(self,b_id,b_name,auth,price):
                self.b_id=b_id
                self.b_name=b_name
                self.auth=auth
                self.price=price
                
        def display_book(self):
                print(f"Book id :{self.b_id}\n Book Name: {self.b_name}\n Author Name:{self.auth}\n Price:{self.price}")
                
class Student:
        def __init__(self,std_id,std_name,fine_amt):
                self.std_id=std_id
                self.std_name=std_name
                self.__fine_amt=fine_amt
                
        def get_fine_amt(self):
                return self.__fine_amt
        
        def set_fine_amt(self,amount):
                # print("")
                # self.__fine_amt=amount
                
                if self.__fine_amt<0:
                        self.__fine_amt=amount
                print("You enter value is wrong please try again !")
                
                
b1=Book(1,'Python','Johns',200)
b1.display_book()

b2=Book(2,'DSA','Jonason',1000)
b2.display_book()

s=Student(11,'Raju',120)
print("Display Student Fine:",s.get_fine_amt())

# print("Update fiine:",s.set_fine_amt(200))
s.set_fine_amt(-200)
print("Update Fine:",s.get_fine_amt())