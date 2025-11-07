"""
CONCEPT 11: CLASSES AND OBJECTS (Object-Oriented Programming)
==============================================================

Classes are blueprints for creating objects.
Objects are instances of classes with properties and behaviors.
"""

print("="*70)
print("CLASSES AND OBJECTS IN PYTHON")
print("="*70)

# ==============================================================================
# CREATING A SIMPLE CLASS
# ==============================================================================

print("\n" + "="*70)
print("CREATING A SIMPLE CLASS")
print("="*70)

class Dog:
    """A simple Dog class"""

    def __init__(self, name, age):
        """Initialize dog with name and age"""
        self.name = name
        self.age = age

    def bark(self):
        """Make the dog bark"""
        return f"{self.name} says Woof!"

    def info(self):
        """Return dog information"""
        return f"{self.name} is {self.age} years old"


# Create objects (instances)
dog1 = Dog("Buddy", 3)
dog2 = Dog("Max", 5)

print(f"Dog 1: {dog1.info()}")
print(f"  {dog1.bark()}")

print(f"\nDog 2: {dog2.info()}")
print(f"  {dog2.bark()}")


# ==============================================================================
# CLASS COMPONENTS EXPLAINED
# ==============================================================================

print("\n" + "="*70)
print("CLASS COMPONENTS")
print("="*70)

explanation = """
CLASS COMPONENTS:

1. __init__() method:
   - Constructor (runs when object is created)
   - Initializes object attributes
   - 'self' refers to the instance being created

2. Instance attributes:
   - self.name, self.age
   - Unique to each object

3. Methods:
   - Functions that belong to the class
   - First parameter is always 'self'
   - Access instance data with self.attribute

4. 'self' parameter:
   - Refers to the current instance
   - Used to access attributes and methods
"""
print(explanation)


# ==============================================================================
# A MORE COMPLETE CLASS
# ==============================================================================

print("\n" + "="*70)
print("A MORE COMPLETE CLASS")
print("="*70)

class Student:
    """A class representing a student"""

    # Class attribute (shared by all instances)
    school = "Python Academy"

    def __init__(self, name, age, grade):
        """Initialize student"""
        self.name = name
        self.age = age
        self.grade = grade
        self.courses = []

    def add_course(self, course):
        """Add a course"""
        self.courses.append(course)

    def remove_course(self, course):
        """Remove a course"""
        if course in self.courses:
            self.courses.remove(course)

    def get_info(self):
        """Get student information"""
        return f"{self.name}, {self.age} years old, Grade {self.grade}"

    def list_courses(self):
        """List all courses"""
        if self.courses:
            return f"Courses: {', '.join(self.courses)}"
        return "No courses enrolled"


# Create student
alice = Student("Alice", 12, 7)
print(alice.get_info())
print(f"School: {alice.school}")

# Add courses
alice.add_course("Math")
alice.add_course("Science")
alice.add_course("English")
print(alice.list_courses())

# Remove course
alice.remove_course("Science")
print(alice.list_courses())


# ==============================================================================
# CLASS vs INSTANCE ATTRIBUTES
# ==============================================================================

print("\n" + "="*70)
print("CLASS vs INSTANCE ATTRIBUTES")
print("="*70)

class Counter:
    """Demonstrate class and instance attributes"""

    # Class attribute (shared by all instances)
    total_count = 0

    def __init__(self, name):
        # Instance attribute (unique to each instance)
        self.name = name
        self.count = 0
        Counter.total_count += 1

    def increment(self):
        self.count += 1


counter1 = Counter("First")
counter2 = Counter("Second")

counter1.increment()
counter1.increment()
counter2.increment()

print(f"{counter1.name} count: {counter1.count}")
print(f"{counter2.name} count: {counter2.count}")
print(f"Total counters created: {Counter.total_count}")


# ==============================================================================
# SPECIAL METHODS (Magic Methods)
# ==============================================================================

print("\n" + "="*70)
print("SPECIAL METHODS (Magic Methods)")
print("="*70)

class Book:
    """Book class with special methods"""

    def __init__(self, title, author, pages):
        self.title = title
        self.author = author
        self.pages = pages

    def __str__(self):
        """String representation for print()"""
        return f"'{self.title}' by {self.author}"

    def __repr__(self):
        """Official representation"""
        return f"Book('{self.title}', '{self.author}', {self.pages})"

    def __len__(self):
        """Length (number of pages)"""
        return self.pages

    def __eq__(self, other):
        """Equality comparison"""
        return self.title == other.title and self.author == other.author


book1 = Book("Python Basics", "John Doe", 200)
book2 = Book("Python Basics", "John Doe", 200)

print(f"str(book1): {str(book1)}")
print(f"repr(book1): {repr(book1)}")
print(f"len(book1): {len(book1)} pages")
print(f"book1 == book2: {book1 == book2}")


# ==============================================================================
# INHERITANCE
# ==============================================================================

print("\n" + "="*70)
print("INHERITANCE (Creating child classes)")
print("="*70)

class Animal:
    """Base class (parent)"""

    def __init__(self, name, species):
        self.name = name
        self.species = species

    def speak(self):
        return "Some sound"

    def info(self):
        return f"{self.name} is a {self.species}"


class Cat(Animal):
    """Child class inheriting from Animal"""

    def __init__(self, name, color):
        super().__init__(name, "Cat")  # Call parent __init__
        self.color = color

    def speak(self):
        """Override parent method"""
        return "Meow!"

    def describe(self):
        return f"{self.name} is a {self.color} cat"


class Bird(Animal):
    """Another child class"""

    def __init__(self, name, can_fly):
        super().__init__(name, "Bird")
        self.can_fly = can_fly

    def speak(self):
        """Override parent method"""
        return "Chirp!"


# Create instances
cat = Cat("Whiskers", "orange")
bird = Bird("Tweety", True)

print(cat.info())
print(f"  Sound: {cat.speak()}")
print(f"  Description: {cat.describe()}")

print(f"\n{bird.info()}")
print(f"  Sound: {bird.speak()}")
print(f"  Can fly: {bird.can_fly}")


# ==============================================================================
# ENCAPSULATION (Private attributes)
# ==============================================================================

print("\n" + "="*70)
print("ENCAPSULATION (Data hiding)")
print("="*70)

class BankAccount:
    """Bank account with private balance"""

    def __init__(self, owner, balance=0):
        self.owner = owner
        self.__balance = balance  # Private attribute (starts with __)

    def deposit(self, amount):
        """Deposit money"""
        if amount > 0:
            self.__balance += amount
            return f"Deposited ${amount}. New balance: ${self.__balance}"
        return "Invalid amount"

    def withdraw(self, amount):
        """Withdraw money"""
        if amount > 0 and amount <= self.__balance:
            self.__balance -= amount
            return f"Withdrew ${amount}. New balance: ${self.__balance}"
        return "Invalid amount or insufficient funds"

    def get_balance(self):
        """Get current balance"""
        return self.__balance


account = BankAccount("Ron", 100)
print(f"Owner: {account.owner}")
print(f"Initial balance: ${account.get_balance()}")
print(account.deposit(50))
print(account.withdraw(30))
print(f"Final balance: ${account.get_balance()}")

# print(account.__balance)  # This would cause an AttributeError!


# ==============================================================================
# PROPERTY DECORATORS
# ==============================================================================

print("\n" + "="*70)
print("PROPERTY DECORATORS (Getters and Setters)")
print("="*70)

class Temperature:
    """Temperature class with validation"""

    def __init__(self, celsius):
        self._celsius = celsius

    @property
    def celsius(self):
        """Get temperature in Celsius"""
        return self._celsius

    @celsius.setter
    def celsius(self, value):
        """Set temperature with validation"""
        if value < -273.15:
            raise ValueError("Temperature below absolute zero!")
        self._celsius = value

    @property
    def fahrenheit(self):
        """Get temperature in Fahrenheit"""
        return (self._celsius * 9/5) + 32

    @fahrenheit.setter
    def fahrenheit(self, value):
        """Set temperature via Fahrenheit"""
        self.celsius = (value - 32) * 5/9


temp = Temperature(25)
print(f"Temperature: {temp.celsius}°C = {temp.fahrenheit:.1f}°F")

temp.celsius = 30
print(f"After setting to 30°C: {temp.celsius}°C = {temp.fahrenheit:.1f}°F")

temp.fahrenheit = 86
print(f"After setting to 86°F: {temp.celsius:.1f}°C = {temp.fahrenheit}°F")


# ==============================================================================
# CLASS METHODS AND STATIC METHODS
# ==============================================================================

print("\n" + "="*70)
print("CLASS METHODS AND STATIC METHODS")
print("="*70)

class Pizza:
    """Pizza class with different method types"""

    def __init__(self, size, toppings):
        self.size = size
        self.toppings = toppings

    def describe(self):
        """Instance method"""
        return f"{self.size} pizza with {', '.join(self.toppings)}"

    @classmethod
    def margherita(cls, size):
        """Class method - alternative constructor"""
        return cls(size, ["mozzarella", "tomato", "basil"])

    @staticmethod
    def is_valid_size(size):
        """Static method - utility function"""
        return size in ["small", "medium", "large"]


# Regular instantiation
pizza1 = Pizza("large", ["pepperoni", "mushrooms"])
print(f"Pizza 1: {pizza1.describe()}")

# Using class method
pizza2 = Pizza.margherita("medium")
print(f"Pizza 2: {pizza2.describe()}")

# Using static method
print(f"\nIs 'medium' valid? {Pizza.is_valid_size('medium')}")
print(f"Is 'huge' valid? {Pizza.is_valid_size('huge')}")


# ==============================================================================
# PRACTICE EXERCISES
# ==============================================================================

print("\n" + "="*70)
print("PRACTICE EXERCISES")
print("="*70)

# Exercise 1: Rectangle class
print("\nExercise 1: Rectangle Class")

class Rectangle:
    def __init__(self, length, width):
        self.length = length
        self.width = width

    def area(self):
        return self.length * self.width

    def perimeter(self):
        return 2 * (self.length + self.width)


rect = Rectangle(10, 5)
print(f"  Rectangle: {rect.length} x {rect.width}")
print(f"  Area: {rect.area()}")
print(f"  Perimeter: {rect.perimeter()}")

# Exercise 2: Car class
print("\nExercise 2: Car Class")

class Car:
    def __init__(self, make, model, year):
        self.make = make
        self.model = model
        self.year = year
        self.odometer = 0

    def drive(self, miles):
        self.odometer += miles

    def __str__(self):
        return f"{self.year} {self.make} {self.model}"


car = Car("Toyota", "Camry", 2020)
print(f"  Car: {car}")
print(f"  Initial odometer: {car.odometer}")
car.drive(100)
car.drive(50)
print(f"  After driving: {car.odometer} miles")

# Exercise 3: Person class with inheritance
print("\nExercise 3: Person and Employee Classes")

class Person:
    def __init__(self, name, age):
        self.name = name
        self.age = age

    def introduce(self):
        return f"Hi, I'm {self.name}, {self.age} years old"


class Employee(Person):
    def __init__(self, name, age, employee_id, salary):
        super().__init__(name, age)
        self.employee_id = employee_id
        self.salary = salary

    def introduce(self):
        return f"{super().introduce()}, Employee ID: {self.employee_id}"


emp = Employee("Alice", 30, "E123", 50000)
print(f"  {emp.introduce()}")
print(f"  Salary: ${emp.salary}")


# ==============================================================================
# TRY IT YOURSELF
# ==============================================================================

print("\n" + "="*70)
print("TRY IT YOURSELF")
print("="*70)

exercises = """
1. Create a Circle class with radius, area(), and circumference() methods
2. Create a Library class that can add, remove, and list books
3. Create a VideoGame class with title, genre, and rating attributes
4. Create a BankAccount class with deposit, withdraw, and transfer methods
5. Create a Shape base class and Square, Triangle child classes

Try modifying this file and running it again!
"""
print(exercises)

# Your code here:
# TODO: Try the exercises above!
