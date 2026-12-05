# Add a method is_passing() to your Student class. It should print "Pass" if marks are 40 or above, otherwise "Fail".
#  Then call it on both p1 and p2.

# Hint: Inside the method, use self.marks to get the student's marks.

# class Student:
#     def __init__ (self,name,marks):
#         self.name=name
#         self.marks=marks

#     def is_passing(self):
#         if self.marks>=40:
#             return 'Pass'
#         else:
#             return 'Fail'

# p1=Student('Mark',65)
# p2=Student('John',25)
# print(p1.is_passing())
# print(p2.is_passing())





# Create a parent class Animal:

# In __init__, save the name
# Add a method eat() that prints: "<name> is eating"

# Then create a child class Dog that inherits from Animal:

# Dog has its own method bark() that prints: "<name> says Woof!"

# Create a Dog object named "Bruno" and call both methods: eat() and bark().

# class Animal:
#     def __init__(self,name):
#         self.name=name
#     def eat(self):
#         return f'{self.name} is eating'
# class Dog(Animal):
#     def bark(self):
#         return f'{self.name} says woof'

# d1=Dog('Bruno')
# print(d1.eat())
# print(d1.bark())

# Create a class Person with name and age saved in __init__, and a method intro() that returns "I am <name>, <age> years old".

# Then create a class Employee(Person) with an extra attribute salary.
# Because it needs extra data, it must write its own __init__ and call super().__init__(...).

# Create Employee("Ravi", 30, 50000) and print:

# intro()
# the salary

class Person:
    def __init__(self,name,age):
        self.name=name
        self.age=age
    def intro(self):
        return f'I am {self.name},{self.age} years old'
class Employee(Person):
    def __init__(self,name,age,salary):
        super(). __init__(name,age)
        self.salary=salary

a1=Employee('Ravi',30,50000)
print(a1.intro())
print(a1.salary)
