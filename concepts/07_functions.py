"""
CONCEPT 7: FUNCTIONS
====================

Functions are reusable blocks of code that perform specific tasks.
They help organize code and avoid repetition.
"""

print("="*70)
print("FUNCTIONS IN PYTHON")
print("="*70)

# ==============================================================================
# DEFINING FUNCTIONS
# ==============================================================================

print("\n" + "="*70)
print("DEFINING AND CALLING FUNCTIONS")
print("="*70)

# Basic function
def greet():
    """This function prints a greeting"""
    print("Hello, World!")

print("Calling greet():")
greet()

# Function with parameter
def greet_person(name):
    """Greet a person by name"""
    print(f"Hello, {name}!")

print("\nCalling greet_person('Ron'):")
greet_person("Ron")

# Function with multiple parameters
def greet_full(first_name, last_name):
    """Greet with full name"""
    print(f"Hello, {first_name} {last_name}!")

print("\nCalling greet_full('Ron', 'Smith'):")
greet_full("Ron", "Smith")


# ==============================================================================
# RETURN VALUES
# ==============================================================================

print("\n" + "="*70)
print("RETURN VALUES")
print("="*70)

# Function that returns a value
def add(a, b):
    """Add two numbers and return the result"""
    return a + b

result = add(5, 3)
print(f"add(5, 3) = {result}")

# Multiple return values
def get_min_max(numbers):
    """Return minimum and maximum from a list"""
    return min(numbers), max(numbers)

nums = [3, 7, 2, 9, 4]
minimum, maximum = get_min_max(nums)
print(f"\nList: {nums}")
print(f"Min: {minimum}, Max: {maximum}")

# Return different types
def divide(a, b):
    """Divide two numbers, return result and remainder"""
    quotient = a // b
    remainder = a % b
    return quotient, remainder

q, r = divide(17, 5)
print(f"\n17 ÷ 5 = {q} remainder {r}")


# ==============================================================================
# DEFAULT PARAMETERS
# ==============================================================================

print("\n" + "="*70)
print("DEFAULT PARAMETERS")
print("="*70)

def greet_with_title(name, title="Mr."):
    """Greet with optional title"""
    print(f"Hello, {title} {name}!")

print("With default title:")
greet_with_title("Smith")

print("\nWith custom title:")
greet_with_title("Johnson", "Dr.")

# Multiple defaults
def create_profile(name, age=18, country="USA"):
    """Create user profile with defaults"""
    return f"{name}, {age} years old, from {country}"

print("\n" + create_profile("Alice"))
print(create_profile("Bob", 25))
print(create_profile("Charlie", 30, "Canada"))


# ==============================================================================
# KEYWORD ARGUMENTS
# ==============================================================================

print("\n" + "="*70)
print("KEYWORD ARGUMENTS")
print("="*70)

def describe_pet(animal, name, age):
    """Describe a pet"""
    print(f"{name} is a {age}-year-old {animal}")

# Positional arguments
print("Positional arguments:")
describe_pet("dog", "Buddy", 3)

# Keyword arguments (can be in any order)
print("\nKeyword arguments:")
describe_pet(name="Max", age=5, animal="cat")
describe_pet(age=2, animal="rabbit", name="Fluffy")


# ==============================================================================
# ARBITRARY ARGUMENTS (*args)
# ==============================================================================

print("\n" + "="*70)
print("ARBITRARY ARGUMENTS (*args)")
print("="*70)

def sum_all(*numbers):
    """Sum any number of arguments"""
    total = 0
    for num in numbers:
        total += num
    return total

print(f"sum_all(1, 2, 3) = {sum_all(1, 2, 3)}")
print(f"sum_all(1, 2, 3, 4, 5) = {sum_all(1, 2, 3, 4, 5)}")
print(f"sum_all(10, 20) = {sum_all(10, 20)}")

def print_names(*names):
    """Print all names"""
    print("Names:")
    for name in names:
        print(f"  - {name}")

print()
print_names("Alice", "Bob", "Charlie", "David")


# ==============================================================================
# ARBITRARY KEYWORD ARGUMENTS (**kwargs)
# ==============================================================================

print("\n" + "="*70)
print("ARBITRARY KEYWORD ARGUMENTS (**kwargs)")
print("="*70)

def print_info(**info):
    """Print key-value pairs"""
    print("Information:")
    for key, value in info.items():
        print(f"  {key}: {value}")

print_info(name="Ron", age=12, grade=7)
print()
print_info(city="New York", country="USA", population=8000000)


# ==============================================================================
# SCOPE (Local vs Global Variables)
# ==============================================================================

print("\n" + "="*70)
print("VARIABLE SCOPE")
print("="*70)

# Global variable
global_var = "I'm global"

def test_scope():
    # Local variable
    local_var = "I'm local"
    print(f"Inside function - global_var: {global_var}")
    print(f"Inside function - local_var: {local_var}")

test_scope()
print(f"\nOutside function - global_var: {global_var}")
# print(local_var)  # This would cause an error!

# Modifying global variable
counter = 0

def increment():
    global counter
    counter += 1
    print(f"Counter: {counter}")

print("\nIncrementing counter:")
increment()
increment()
increment()


# ==============================================================================
# DOCSTRINGS
# ==============================================================================

print("\n" + "="*70)
print("DOCSTRINGS (Function Documentation)")
print("="*70)

def calculate_area(length, width):
    """
    Calculate the area of a rectangle.

    Parameters:
        length (float): The length of the rectangle
        width (float): The width of the rectangle

    Returns:
        float: The area of the rectangle
    """
    return length * width

# Access docstring
print("Function docstring:")
print(calculate_area.__doc__)

result = calculate_area(5, 3)
print(f"\nArea: {result}")


# ==============================================================================
# LAMBDA FUNCTIONS (Anonymous Functions)
# ==============================================================================

print("\n" + "="*70)
print("LAMBDA FUNCTIONS (One-line functions)")
print("="*70)

# Regular function
def square(x):
    return x ** 2

# Lambda function (equivalent)
square_lambda = lambda x: x ** 2

print(f"Regular function - square(5) = {square(5)}")
print(f"Lambda function - square_lambda(5) = {square_lambda(5)}")

# Lambda with multiple parameters
add = lambda a, b: a + b
print(f"\nadd(3, 4) = {add(3, 4)}")

# Lambda in sorting
students = [
    {"name": "Alice", "grade": 85},
    {"name": "Bob", "grade": 92},
    {"name": "Charlie", "grade": 78}
]

print("\nStudents sorted by grade:")
sorted_students = sorted(students, key=lambda s: s["grade"])
for student in sorted_students:
    print(f"  {student['name']}: {student['grade']}")


# ==============================================================================
# RECURSION
# ==============================================================================

print("\n" + "="*70)
print("RECURSION (Function calling itself)")
print("="*70)

def factorial(n):
    """Calculate factorial using recursion"""
    if n == 0 or n == 1:
        return 1
    else:
        return n * factorial(n - 1)

print("Factorials:")
for i in range(6):
    print(f"  {i}! = {factorial(i)}")

# Countdown example
def countdown(n):
    """Countdown from n to 0"""
    if n <= 0:
        print("  Blast off! 🚀")
    else:
        print(f"  {n}...")
        countdown(n - 1)

print("\nCountdown:")
countdown(5)


# ==============================================================================
# COMMON FUNCTION PATTERNS
# ==============================================================================

print("\n" + "="*70)
print("COMMON FUNCTION PATTERNS")
print("="*70)

# Pattern 1: Validator
def is_valid_email(email):
    """Check if email format is valid"""
    return "@" in email and "." in email

print("Pattern 1: Validator")
print(f"  is_valid_email('user@example.com'): {is_valid_email('user@example.com')}")
print(f"  is_valid_email('invalid.email'): {is_valid_email('invalid.email')}")

# Pattern 2: Transformer
def to_title_case(text):
    """Convert text to title case"""
    words = text.split()
    return " ".join(word.capitalize() for word in words)

print("\nPattern 2: Transformer")
print(f"  to_title_case('hello world'): '{to_title_case('hello world')}'")

# Pattern 3: Calculator
def calculate(operation, a, b):
    """Perform arithmetic operation"""
    if operation == "add":
        return a + b
    elif operation == "subtract":
        return a - b
    elif operation == "multiply":
        return a * b
    elif operation == "divide":
        return a / b if b != 0 else "Error: Division by zero"
    else:
        return "Unknown operation"

print("\nPattern 3: Calculator")
print(f"  calculate('add', 5, 3) = {calculate('add', 5, 3)}")
print(f"  calculate('multiply', 4, 7) = {calculate('multiply', 4, 7)}")

# Pattern 4: Filter function
def filter_evens(numbers):
    """Return only even numbers from list"""
    return [n for n in numbers if n % 2 == 0]

print("\nPattern 4: Filter")
nums = [1, 2, 3, 4, 5, 6, 7, 8, 9, 10]
print(f"  Numbers: {nums}")
print(f"  Evens: {filter_evens(nums)}")


# ==============================================================================
# PRACTICE EXERCISES
# ==============================================================================

print("\n" + "="*70)
print("PRACTICE EXERCISES")
print("="*70)

# Exercise 1: Temperature converter
def celsius_to_fahrenheit(celsius):
    """Convert Celsius to Fahrenheit"""
    return (celsius * 9/5) + 32

print("\nExercise 1: Temperature Converter")
temp_c = 25
temp_f = celsius_to_fahrenheit(temp_c)
print(f"  {temp_c}°C = {temp_f}°F")

# Exercise 2: Check if prime
def is_prime(n):
    """Check if number is prime"""
    if n < 2:
        return False
    for i in range(2, int(n**0.5) + 1):
        if n % i == 0:
            return False
    return True

print("\nExercise 2: Prime Number Checker")
for num in [2, 7, 10, 13, 15]:
    print(f"  {num} is prime: {is_prime(num)}")

# Exercise 3: Find average
def calculate_average(numbers):
    """Calculate average of numbers"""
    if len(numbers) == 0:
        return 0
    return sum(numbers) / len(numbers)

print("\nExercise 3: Calculate Average")
scores = [85, 92, 78, 90, 88]
avg = calculate_average(scores)
print(f"  Scores: {scores}")
print(f"  Average: {avg:.2f}")

# Exercise 4: Count words
def count_words(text):
    """Count words in text"""
    return len(text.split())

print("\nExercise 4: Word Counter")
sentence = "Python is a great programming language"
count = count_words(sentence)
print(f"  Text: '{sentence}'")
print(f"  Word count: {count}")

# Exercise 5: Create greeting
def create_greeting(name, time_of_day="day"):
    """Create personalized greeting"""
    greetings = {
        "morning": "Good morning",
        "afternoon": "Good afternoon",
        "evening": "Good evening",
        "day": "Hello"
    }
    greeting = greetings.get(time_of_day, "Hello")
    return f"{greeting}, {name}!"

print("\nExercise 5: Greeting Creator")
print(f"  {create_greeting('Ron')}")
print(f"  {create_greeting('Alice', 'morning')}")
print(f"  {create_greeting('Bob', 'evening')}")


# ==============================================================================
# TRY IT YOURSELF
# ==============================================================================

print("\n" + "="*70)
print("TRY IT YOURSELF")
print("="*70)

exercises = """
1. Write a function that checks if a password is strong (min 8 chars, has numbers)
2. Create a function that reverses a string
3. Write a function that finds the maximum value in a list
4. Create a function that removes duplicates from a list
5. Write a function that generates a multiplication table

Try modifying this file and running it again!
"""
print(exercises)

# Your code here:
# TODO: Try the exercises above!
