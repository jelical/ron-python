"""
CONCEPT 1: VARIABLES AND DATA TYPES
====================================

Variables are like containers that store information.
Data types are the kinds of information we can store.
"""

print("="*70)
print("VARIABLES AND DATA TYPES")
print("="*70)

# ==============================================================================
# WHAT IS A VARIABLE?
# ==============================================================================
"""
A variable is a name that refers to a value.
Think of it like a box with a label on it.
"""

# Creating variables (assignment)
name = "Ron"  # String (text)
age = 12  # Integer (whole number)
height = 1.55  # Float (decimal number)
is_student = True  # Boolean (True or False)

print("\nMy variables:")
print(f"Name: {name}")
print(f"Age: {age}")
print(f"Height: {height}m")
print(f"Is student: {is_student}")


# ==============================================================================
# MAIN DATA TYPES IN PYTHON
# ==============================================================================

print("\n" + "="*70)
print("DATA TYPES")
print("="*70)

# 1. STRING (str) - Text
greeting = "Hello, World!"
favorite_game = 'Minecraft'  # Can use single or double quotes
print(f"\nStrings: {greeting}, {favorite_game}")
print(f"Type: {type(greeting)}")

# 2. INTEGER (int) - Whole numbers
score = 100
temperature = -5
print(f"\nIntegers: {score}, {temperature}")
print(f"Type: {type(score)}")

# 3. FLOAT (float) - Decimal numbers
pi = 3.14159
price = 19.99
print(f"\nFloats: {pi}, {price}")
print(f"Type: {type(pi)}")

# 4. BOOLEAN (bool) - True or False
is_raining = False
is_sunny = True
print(f"\nBooleans: {is_raining}, {is_sunny}")
print(f"Type: {type(is_raining)}")

# 5. NONE - Represents "nothing" or "no value"
result = None
print(f"\nNone: {result}")
print(f"Type: {type(result)}")


# ==============================================================================
# CHECKING TYPES
# ==============================================================================

print("\n" + "="*70)
print("CHECKING DATA TYPES")
print("="*70)

x = 42
print(f"x = {x}")
print(f"Type of x: {type(x)}")
print(f"Is x an integer? {isinstance(x, int)}")
print(f"Is x a string? {isinstance(x, str)}")


# ==============================================================================
# CONVERTING BETWEEN TYPES (TYPE CASTING)
# ==============================================================================

print("\n" + "="*70)
print("TYPE CONVERSION")
print("="*70)

# String to Integer
age_string = "15"
age_number = int(age_string)
print(f"String '{age_string}' converted to integer: {age_number}")

# Integer to String
score = 100
score_string = str(score)
print(f"Integer {score} converted to string: '{score_string}'")

# String to Float
price_string = "9.99"
price_number = float(price_string)
print(f"String '{price_string}' converted to float: {price_number}")

# Float to Integer (removes decimal part)
decimal = 7.8
whole = int(decimal)
print(f"Float {decimal} converted to integer: {whole}")


# ==============================================================================
# VARIABLE NAMING RULES
# ==============================================================================

print("\n" + "="*70)
print("VARIABLE NAMING RULES")
print("="*70)

rules = """
✅ ALLOWED:
   - Letters (a-z, A-Z)
   - Numbers (but not at the start)
   - Underscore (_)

   Examples:
   my_name = "Ron"
   age2 = 12
   _private = "secret"

❌ NOT ALLOWED:
   - Starting with a number
   - Spaces in names
   - Special characters (@, #, $, etc.)
   - Keywords (if, for, while, etc.)

   Examples of ERRORS:
   2fast = "error"     # Can't start with number
   my name = "error"   # No spaces allowed
   my-name = "error"   # No hyphens
   for = "error"       # 'for' is a keyword

💡 BEST PRACTICES:
   - Use descriptive names: student_name (not x)
   - Use lowercase with underscores: my_variable
   - Constants in UPPERCASE: MAX_SPEED = 100
"""
print(rules)


# ==============================================================================
# PRACTICE EXERCISES
# ==============================================================================

print("\n" + "="*70)
print("PRACTICE EXERCISES")
print("="*70)

# Exercise 1: Create variables for a person
print("\nExercise 1: Personal Information")
student_name = "Alice"
student_age = 14
student_grade = 8.5
is_passing = True

print(f"Student: {student_name}")
print(f"Age: {student_age}")
print(f"Grade: {student_grade}")
print(f"Passing: {is_passing}")

# Exercise 2: Type conversions
print("\nExercise 2: Calculator Input")
num1_str = "25"
num2_str = "30"
num1 = int(num1_str)
num2 = int(num2_str)
total = num1 + num2
print(f"{num1_str} + {num2_str} = {total}")

# Exercise 3: Multiple assignments
print("\nExercise 3: Multiple Assignments")
x, y, z = 10, 20, 30  # Assign multiple variables at once
print(f"x={x}, y={y}, z={z}")

a = b = c = 100  # Assign same value to multiple variables
print(f"a={a}, b={b}, c={c}")


# ==============================================================================
# TRY IT YOURSELF
# ==============================================================================

print("\n" + "="*70)
print("TRY IT YOURSELF")
print("="*70)

exercises = """
1. Create a variable with your favorite movie and print it
2. Store your birth year in a variable and calculate your age
3. Create variables for length and width, calculate area
4. Convert the string "123" to an integer and add 77 to it
5. Create a boolean variable that checks if 10 > 5

Try modifying this file and running it again!
"""
print(exercises)

# Your code here:
# TODO: Try the exercises above!
