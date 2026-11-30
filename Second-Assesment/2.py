"""Implementation 2
Continue your previous Employee program.

Requirements:
1. Create a method called display().
2. Display Employee ID, Employee Name and Salary.
3. Create two Employee objects with different details.
4. Call display() for both objects."""

class Employee:
        def __init__(self,Emp_id,Emp_name,salary):
                self.Emp_id=Emp_id
                self.Emp_name=Emp_name
                self.salary=salary
                
        def Display(self):
                print(f'Employee ID :{self.Emp_id} \n Employee Name:{self.Emp_name} \n Salary: {self.salary}')
                
e1=Employee(1,'Viraj',12300)
e1.Display()

e2=Employee(2,'Rohit',32100)
e2.Display()

                