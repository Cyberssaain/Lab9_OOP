# ==========================================
# Activity 8: Data and Observation Runner (1-20)
# Name: Gerald Angelo Q. Cabiles
# ID Number: TUPM-26-1094
# GitHub: Cyberssaain
# Instructor: Engr. Gilfred Allen M. Madrigal
# ==========================================

snippets = {
    1: """
class Car:
    def _init (self, brand, model):
        self.brand
        self.model
    def display_info(self):
        return f"Car: {self.brand {self.model}"
my_car
Car ("Toyota", "Corolla")
print(my_car.display_info())
""",
    2: """
class Student:
    def _init__(self, name, grade):
        self.name
        self.grade
    def get_info():
        return f"Student: {self.name}, Grade: {self.grade}"
student1
Student("Allen", "A")
print(student1.get_info())
""",
    3: """
class BankAccount:
    def _init__(self, account_holder, balance):
        self._balance
        self.account_holder
    def deposit(self, amount):
        self._balance += amount
        return f"New Balance: self. balance}"
    def get_balance(self):
        return f"Balance: {self._balance}"
account
BankAccount("John Doe", 1000)
print(account.deposit(500))
print(account.get_balance())
""",
    4: """
class Animal:
    def speak(self):
        return "Some sound"
class Dog(Animal):
    def speak(self):
        return "Bark!"
dog = Dog()
print(dog.speak())
""",
    5: """
class Vehicle:
    def move(self):
        return "Vehicle is moving"
class Car(Vehicle):
    def fuel_type(self):
        return "Uses gasoline"
class ElectricCar(Car):
    def fuel_type(self):
        return "Uses electricity"
tesla = ElectricCar()
print(tesla.move())
print(tesla.fuel_type())
""",
    6: """
class Device:
    def power_on(self):
        return "Device is turning on"
class Smartphone(Device):
    def power_on(self):
        return "Smartphone is booting up"
phone = Smartphone()
print(phone.power_on())
""",
    7: """
class Box:
    def __init__(self, weight):
        self.weight = weight
    def _add_(self, other):
        return self.weight + other.weight
box1
Box(5)
box2
Box(10)
box3
box1 + box2
print(f"Total weight: {box3.weight kg")
""",
    8: """
from abc import ABC, abstractmethod
class Appliance(ABC):
    @abstractmethod
    def turn_on(self):
        pass
class Fan(Appliance):
    def turn_on(self):
        return "Fan is spinning
fan = Fan()
print(fan.turn_on())
""",
    9: """
class Engine:
    def start(self):
        return "Engine started"
class Wheels
    def roll(self):
        return "Wheels rolling"
class Car(Engine, Wheels):
    def drive(self):
        return "Car is moving"
my_car
Car()
print(my_car.start())
print(my_car.roll())
print(my_car.drive()
""",
    10: """
class MathOperations:
    @staticmethod
    def square(num):
        return num * num
number
int(input("Enter a number: "))
print("Square:", MathOperations.square(number))
""",
    11: """
class Book:
    def _init__(self, title, author):
        self.title
        self.author
    def get_info(self):
        return f"{self.title} by {self.author}"
book1
Book("1984")
print(book1.get_info())
""",
    12: """
class Product:
    def _init__(self, name, price):
        self.name
        self.price = price
    def get_details(self):
        return f"{self.name} costs ${self.price}"
product1
Product("Laptop", 1200)
print(product1.get_details())
""",
    13: """
class Person:
    def _init__(self, name):
        self.name
    def greet():
        return f"Hello, {self.name}"
p
Person("Alice")
print(p.greet())
""",
    14: """
class ATM:
    def __init__(self, balance):
        self.balance
    def withdraw(self, amount):
        if amount > self.balance:
            return "Insufficient balance"
        self.balance - amount
        return f"Withdrawn {amount}, Remaining balance: {self.balance}"
atm
ATM(1000)
print(atm.withdraw(200))
""",
    15: """
class Employee:
    def _init__(self, name, salary):
        self.name = name
        self.salary = salary
    emp1
    Employee("Michael", 5000)
    print(emp1.display())
""",
    16: """
class Patient:
    def _init__(self, name, age, disease):
        self.name
        self.age
        self.disease
    def get_info(self):
        return f"Patient: {self.name}, Age: {self.age , Disease: {self.disease}"
patient1 = Patient("John Cruz", 45, "Diabetes")
print(patient1.get_info())
""",
    17: """
class Teacher:
    def _init__(self, name, subject):
        self.name
        self.subject = subject
    def teach(self):
        return f"{self.name} is teaching {self.subject}"
teacher1
Teacher("Mr. Smith", "Mathematics")
print(teacher1.teach())
""",
    18: """
class Flight:
    def __init__(self, flight_number, destination):
        self.flight_number = flight_number
        self.destination
    def book_ticket(self):
        return f"Ticket booked for flight {self.flight_number} to {self.destination}"
flight1
Flight(101)
print(flight1.book_ticket())
""",
    19: """
class SmartDevice:
    def _init__(self, device_name, status="0ff"):
        self.device_name = device_name
        self.status
    def turn_on(self):
        self.status = "0n"
        return f"{self.device_name} is now {self.status}"
light
SmartDevice("Living Room Light")
print(light.turn_on())
""",
    20: """
class Library:
    def _init__(self):
        self.books []
    def add_book(self, title):
        self.books.append(title)
        return f"Book '{title}' added to the "
    def show_books(self):
        return f"Available Books: {', '.join(self.books)}"
library = Library()
print(library.add_book("Python Programming"))
print(library.show_books())
""",
}

for num, code in snippets.items():
    print(f"=== Snippet {num} ===")
    try:
        exec(code, {})
    except Exception as e:
        print(f"{type(e).__name__}: {e}")