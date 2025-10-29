class Car:
    def __init__(self, brand, model, year):
        self.brand = brand
        self.model = model
        self.year = year
car1 = Car("Toyota", "Corolla", 2022)
print(f"Brand: {car1.brand}, Model: {car1.model}, Year: {car1.year}")

#task2
class Car:
    def __init__(self, brand, model, year):
        self.brand = brand
        self.model = model
        self.year = year

    def start_engine(self):
        print("Engine started!")

car1 = Car("Honda", "Civic", 2023)
car1.start_engine()

#task3
class Car:
    def __init__(self, brand, model, year):
        self.brand = brand
        self.model = model
        self.year = year

    def show_details(self):
        print(f"{self.year} {self.brand} {self.model}")

car1 = Car("Tesla", "Model 3", 2024)
car2 = Car("Ford", "Mustang", 2021)

car1.show_details()
car2.show_details()

#task4
class BankAccount:
    def __init__(self, balance=0):
        self.__balance = balance  # Private attribute

    def deposit(self, amount):
        if amount > 0:
            self.__balance += amount
            print(f"Deposited ${amount}")
        else:
            print("Invalid deposit amount")

    def withdraw(self, amount):
        if 0 < amount <= self.__balance:
            self.__balance -= amount
            print(f"Withdrew ${amount}")
        else:
            print("Insufficient balance")

    def check_balance(self):
        print(f"Current Balance: ${self.__balance}")

account = BankAccount(1000)
account.deposit(500)
account.withdraw(200)
account.check_balance()

#task5
class Vehicle:
    def __init__(self, brand, model):
        self.brand = brand
        self.model = model

    def show_details(self):
        print(f"Brand: {self.brand}, Model: {self.model}")

class Car(Vehicle):
    def __init__(self, brand, model, seats):
        super().__init__(brand, model)
        self.seats = seats

car1 = Car("BMW", "X5", 5)
car1.show_details()

#task6
class Vehicle:
    def show_details(self):
        print("This is a vehicle.")

class Car(Vehicle):
    def show_details(self):
        print("This is a car with 4 wheels.")

v1 = Vehicle()
c1 = Car()

v1.show_details()
c1.show_details()

#task7
class Teacher:
    def work(self):
        print("Teaching students.")

class Researcher:
    def work(self):
        print("Conducting research.")

class Professor(Teacher, Researcher):
    def guide(self):
        print("Guiding students and managing projects.")

prof = Professor()
prof.work()   # Calls Teacher's method (order of inheritance)
prof.guide()

#task8
from abc import ABC, abstractmethod

class Shape(ABC):
    @abstractmethod
    def area(self):
        pass

class Circle(Shape):
    def __init__(self, radius):
        self.radius = radius

    def area(self):
        return 3.14 * self.radius ** 2

class Rectangle(Shape):
    def __init__(self, length, width):
        self.length = length
        self.width = width

    def area(self):
        return self.length * self.width

circle = Circle(5)
rect = Rectangle(4, 6)

print("Circle Area:", circle.area())
print("Rectangle Area:", rect.area())

#task9
class Vector:
    def __init__(self, x, y):
        self.x = x
        self.y = y

    def __add__(self, other):
        return Vector(self.x + other.x, self.y + other.y)

    def __str__(self):
        return f"Vector({self.x}, {self.y})"

v1 = Vector(2, 3)
v2 = Vector(4, 1)
v3 = v1 + v2

print(v3)

#task10
class Person:
    count = 0  # Class variable

    def __init__(self, name, age):
        self.name = name
        self.age = age
        Person.count += 1

    @classmethod
    def count_people(cls):
        print(f"Total People: {cls.count}")

    @staticmethod
    def is_adult(age):
        return age >= 18

p1 = Person("Abi", 22)
p2 = Person("Banu", 17)

Person.count_people()
print("Is Abi an adult?", Person.is_adult(p1.age))
print("Is Banu an adult?", Person.is_adult(p2.age))

#task11

class BankAccount:
    def __init__(self, balance=0):
        self.__balance = balance

    def deposit(self, amount):
        if amount > 0:
            self.__balance += amount
            self.save_transaction(f"Deposited ${amount}")
        else:
            print("Invalid deposit amount")

    def withdraw(self, amount):
        if 0 < amount <= self.__balance:
            self.__balance -= amount
            self.save_transaction(f"Withdrew ${amount}")
        else:
            print("Insufficient balance")

    def check_balance(self):
        print(f"Current Balance: ${self.__balance}")

    def save_transaction(self, text):
        with open("transactions.txt", "a") as f:
            f.write(text + "\n")

    def view_transactions(self):
        with open("transactions.txt", "r") as f:
            print(f.read())

account = BankAccount(1000)
account.deposit(500)
account.withdraw(200)
account.check_balance()
account.view_transactions()

#task12
class Student:
    def __init__(self, name, age, marks):
        self.name = name
        self.age = age
        self.marks = marks

    def update_marks(self, new_marks):
        self.marks = new_marks
        print(f"{self.name}'s marks updated to {self.marks}")

    def display_details(self):
        print(f"Name: {self.name}, Age: {self.age}, Marks: {self.marks}")

# Example usage
s1 = Student("banu", 20, 85)
s1.display_details()
s1.update_marks(90)
s1.display_details()


#task13
class Employee:
    def __init__(self, name, emp_id, salary):
        self.name = name
        self.emp_id = emp_id
        self.salary = salary

    def calculate_salary_after_tax(self):
        tax = self.salary * 0.1  # 10% tax
        return self.salary - tax

    def give_raise(self, amount):
        self.salary += amount
        print(f"{self.name} got a raise of ${amount}. New salary: ${self.salary}")

    def save_to_file(self):
        with open("employees.txt", "a") as f:
            f.write(f"{self.name}, ID: {self.emp_id}, Salary: ${self.salary}\n")

emp1 = Employee("Abi", 101, 5000)
print("Salary after tax:", emp1.calculate_salary_after_tax())
emp1.give_raise(1000)
emp1.save_to_file()




