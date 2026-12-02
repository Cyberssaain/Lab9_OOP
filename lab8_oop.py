# ==========================================
# Activity 8: Object-Oriented Programming (OOP)
# Name: Gerald Angelo Q. Cabiles
# ID Number: TUPM-26-1094
# GitHub: Cyberssaain
# Instructor: Engr. Gilfred Allen M. Madrigal
# ==========================================

# --- 1. Creating a Class and Object ---
class Car:
    def __init__(self, brand, model, year):
        self.brand = brand
        self.model = model
        self.year = year

    def display_info(self):
        return f"{self.year} {self.brand} {self.model}"

my_car = Car("Toyota", "Corolla", 2022)
print(my_car.display_info())

# Try It: Laptop class
class Laptop:
    def __init__(self, brand, processor, ram):
        self.brand = brand
        self.processor = processor
        self.ram = ram

    def get_specs(self):
        return f"Laptop: {self.brand} | Processor: {self.processor} | RAM: {self.ram}"

my_laptop = Laptop("Dell", "Intel Core i7", "16GB")
print(my_laptop.get_specs())

# --- 2. Implementing Encapsulation ---
class BankAccount:
    def __init__(self, account_holder, balance):
        self.account_holder = account_holder
        self._balance = balance

    def deposit(self, amount):
        self._balance += amount
        return f"New balance: ${self._balance}"

    def get_balance(self):
        return f"Balance: ${self._balance}"

account = BankAccount("Alice", 5000)
print(account.deposit(1500))
print(account.get_balance())

# Try It: StudentRecord class
class StudentRecord:
    def __init__(self):
        self._grades = []

    def add_grade(self, grade):
        self._grades.append(grade)

    def get_grades(self):
        return self._grades

record = StudentRecord()
record.add_grade(92)
record.add_grade(88)
record.add_grade(95)
print("Student Grades:", record.get_grades())

# --- 3. Applying Inheritance ---
class Person:
    def __init__(self, name):
        self.name = name

    def introduce(self):
        return f"Hi, I'm {self.name}."

class Student(Person):
    def introduce(self):
        return f"Hi, I'm {self.name}, and I'm a student."

person = Person("Allen")
student = Student("Mark")
print(person.introduce())
print(student.introduce())

# Try It: Device and Smartphone
class Device:
    def __init__(self, device_name):
        self.device_name = device_name

    def power_on(self):
        return f"{self.device_name} is powering on."

class Smartphone(Device):
    def power_on(self):
        return f"{self.device_name} (Smartphone) is booting up..."

device = Device("Generic Device")
phone = Smartphone("Gerald's Phone")
print(device.power_on())
print(phone.power_on())

# --- 4. Utilizing Polymorphism ---
class Shape:
    def area(self):
        return "Calculating area..."

class Circle(Shape):
    def __init__(self, radius):
        self.radius = radius

    def area(self):
        return 3.14 * self.radius * self.radius

class Rectangle(Shape):
    def __init__(self, length, width):
        self.length = length
        self.width = width

    def area(self):
        return self.length * self.width

circle = Circle(5)
rectangle = Rectangle(4, 6)
print(f"Circle area: {circle.area()}")
print(f"Rectangle area: {rectangle.area()}")

# Try It: Polymorphism with Device, Smartphone, and Laptop
class PolyDevice:
    def power_on(self):
        return "Device starting..."

class PolySmartphone(PolyDevice):
    def power_on(self):
        return "Smartphone booting to home screen!"

class PolyLaptop(PolyDevice):
    def power_on(self):
        return "Laptop loading operating system!"

def start_device(device):
    print(device.power_on())

start_device(PolySmartphone())
start_device(PolyLaptop())

# --- 5. Object-Oriented Libraries ---
import datetime
import random
import os

current_time = datetime.datetime.now()
print("Current Date and Time:", current_time.strftime("%Y-%m-%d %H:%M:%S"))

# Try It: random and os modules
print("Random float (0 to 1):", random.random())
print("Operating System:", os.name)

# --- 6. Static Methods ---
class MathOperations:
    @staticmethod
    def square(num):
        return num * num

user_input = int(input("Enter a number to square: "))
result = MathOperations.square(user_input)
print("Square of", user_input, ":", result)

# Try It: TemperatureConverter
class TemperatureConverter:
    @staticmethod
    def celsius_to_fahrenheit(celsius):
        return (celsius * 9 / 5) + 32

celsius_val = float(input("Enter temperature in Celsius: "))
fahrenheit_val = TemperatureConverter.celsius_to_fahrenheit(celsius_val)
print(f"{celsius_val}°C is {fahrenheit_val}°F")

# --- 7. Operator Overloading ---
class BankAccountOverload:
    def __init__(self, balance):
        self.balance = balance

    def __add__(self, other):
        return BankAccountOverload(self.balance + other.balance)

account1 = BankAccountOverload(5000)
account2 = BankAccountOverload(3000)
total_balance = account1 + account2
print(f"Total Balance: P{total_balance.balance}")

# Try It: Vector class with + and -
class Vector:
    def __init__(self, x, y):
        self.x = x
        self.y = y

    def __add__(self, other):
        return Vector(self.x + other.x, self.y + other.y)

    def __sub__(self, other):
        return Vector(self.x - other.x, self.y - other.y)

    def __str__(self):
        return f"({self.x}, {self.y})"

v1 = Vector(4, 5)
v2 = Vector(2, 3)
print("Vector Addition:", v1 + v2)
print("Vector Subtraction:", v1 - v2)

# --- 8. Abstract Classes and Methods ---
from abc import ABC, abstractmethod

class Appliance(ABC):
    @abstractmethod
    def turn_on(self):
        pass

class WashingMachine(Appliance):
    def turn_on(self):
        return "Washing machine is now running."

# Try It: Refrigerator subclass
class Refrigerator(Appliance):
    def turn_on(self):
        return "Refrigerator is now cooling."

wm = WashingMachine()
fridge = Refrigerator()
print(wm.turn_on())
print(fridge.turn_on())

# --- 9. Method Resolution Order (MRO) ---
class A:
    def show(self):
        return "Class A"

class B(A):
    def show(self):
        return "Class B"

class C(A):
    def show(self):
        return "Class C"

class D(B, C):
    pass

obj = D()
print(obj.show())

# Try It: Multiple inheritance & D.mro()
class Base1:
    def show(self):
        return "Base1"

class Base2:
    def show(self):
        return "Base2"

class Child(Base1, Base2):
    def show(self):
        return "Child"

class GrandChild(Child, Base2):
    pass

print("GrandChild MRO:", GrandChild.mro())

