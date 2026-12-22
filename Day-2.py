'''
1. Attributes and Methods
Attributes: Variables defined inside a class that store the properties or data of an object.
Methods: Functions defined inside a class that perform specific operations or actions.

2. Instance Variables
Instance variables are variables associated with individual objects of a class, usually 
defined using self. Each object maintains its own separate values.

3. Self Keyword
self refers to the current object of a class. It is used to access instance variables and 
methods within the class.

4. __init__() Constructor
__init__() is a special method that executes automatically when an object is created. It is 
used to initialize the instance variables of an object.
'''

class Employee:
    def __init__(self,emp_id,name,salary,department):
        self.emp_id=emp_id
        self.name=name
        self.salary=salary
        self.department=department

    def display_details(self):
        print("Employee ID:", self.emp_id)
        print("Employee Name:", self.name)
        print("Salary:", self.salary)
        print("Department:", self.department)

    def update_salary(self, new_salary):
        self.salary=new_salary
        print("Salary updated successfully!")

emp1=Employee(101,"Anu",30000,"IT")
emp2=Employee(102,"Sri",40000,"HR")
emp3=Employee(103,"Priya",35000,"Finance")

emp1.display_details()
emp2.display_details()
emp3.display_details()

emp1.update_salary(45000)
emp1.display_details()