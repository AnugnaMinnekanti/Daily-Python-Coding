'''
1. Introduction to OOPs
OOPs is a programming approach based on classes and objects. 
It helps organize code, improve reusability and make programs easier to maintain.

2. Difference between Procedural Programming and OOP
Procedural programming focuses on functions and follows a step-by-step approach
whereas OOP focuses on classes and objects. Procedural programming keeps data and functions separate, 
while OOP groups data and methods together.

3. Why do we need OOPs?
OOPs helps us develop large and complex applications by making code reusable, organized, 
secure and easy to maintain. It reduces code duplication and improves flexibility.

4. Real-world example of OOPs
Banking Application: where BankAccount is a class and different customer accounts are objects. 
Each object has attributes like account number and balance, and methods like deposit, withdraw 
and check balance.

5. Introduction to Classes and Objects
A class is a blueprint used to create objects, containing variables and methods. 
An object is an instance of a class that has its own data and can access the class methods.

ex:create a student class and create multiple student objects
'''
class Student:
    def __init__(self,name,age):
        self.name = name
        self.age =age
    def display(self):
        print("Name:",self.name)
        print("Age:",self.age)
        
s1=Student("Anu","21")
s2=Student("Sri","22")
S3=Student("Jin","35")

s1.display()
s2.display()
S3.display()

