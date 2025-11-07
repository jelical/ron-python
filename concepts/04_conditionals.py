"""
CONCEPT 4: CONDITIONALS (if, elif, else)
=========================================

Conditionals let your program make decisions.
They allow different code to run based on conditions.
"""

print("="*70)
print("CONDITIONALS - MAKING DECISIONS")
print("="*70)

# ==============================================================================
# THE if STATEMENT
# ==============================================================================

print("\n" + "="*70)
print("THE if STATEMENT")
print("="*70)

age = 18

if age >= 18:
    print(f"Age is {age}")
    print("You are an adult!")
    print("You can vote.")

print("\nThis line always runs (not indented)")

# Another example
temperature = 30

if temperature > 25:
    print(f"\nIt's {temperature}°C - It's hot outside!")


# ==============================================================================
# THE if-else STATEMENT
# ==============================================================================

print("\n" + "="*70)
print("THE if-else STATEMENT (Two choices)")
print("="*70)

score = 75

print(f"Score: {score}")
if score >= 50:
    print("Result: PASS ✓")
else:
    print("Result: FAIL ✗")

# Another example
number = 7

print(f"\nNumber: {number}")
if number % 2 == 0:
    print("The number is EVEN")
else:
    print("The number is ODD")


# ==============================================================================
# THE if-elif-else STATEMENT
# ==============================================================================

print("\n" + "="*70)
print("THE if-elif-else STATEMENT (Multiple choices)")
print("="*70)

grade = 85

print(f"Grade: {grade}")
if grade >= 90:
    print("Letter grade: A (Excellent!)")
elif grade >= 80:
    print("Letter grade: B (Good job!)")
elif grade >= 70:
    print("Letter grade: C (Satisfactory)")
elif grade >= 60:
    print("Letter grade: D (Needs improvement)")
else:
    print("Letter grade: F (Failed)")

# Another example - menu selector
print("\n" + "-"*50)
choice = 2

print(f"Menu choice: {choice}")
if choice == 1:
    print("You selected: New Game")
elif choice == 2:
    print("You selected: Load Game")
elif choice == 3:
    print("You selected: Settings")
elif choice == 4:
    print("You selected: Exit")
else:
    print("Invalid choice!")


# ==============================================================================
# NESTED CONDITIONALS
# ==============================================================================

print("\n" + "="*70)
print("NESTED CONDITIONALS (Conditions inside conditions)")
print("="*70)

age = 20
has_license = True

print(f"Age: {age}, Has license: {has_license}")

if age >= 18:
    print("You are old enough to drive.")
    if has_license:
        print("You can drive! ✓")
    else:
        print("But you need a license first.")
else:
    print("You are too young to drive.")
    years_to_wait = 18 - age
    print(f"Wait {years_to_wait} more years.")


# ==============================================================================
# LOGICAL OPERATORS IN CONDITIONS
# ==============================================================================

print("\n" + "="*70)
print("LOGICAL OPERATORS (and, or, not)")
print("="*70)

# AND operator (both must be True)
username = "admin"
password = "1234"

print(f"Username: {username}, Password: {password}")
if username == "admin" and password == "1234":
    print("Login successful! ✓")
else:
    print("Login failed! ✗")

# OR operator (at least one must be True)
print("\n" + "-"*50)
day = "Saturday"
print(f"Day: {day}")
if day == "Saturday" or day == "Sunday":
    print("It's the weekend! 🎉")
else:
    print("It's a weekday.")

# NOT operator (reverse the condition)
print("\n" + "-"*50)
is_raining = False
print(f"Is raining: {is_raining}")
if not is_raining:
    print("Great! Let's go outside!")
else:
    print("Better stay inside.")

# Combining operators
print("\n" + "-"*50)
age = 25
is_student = True
has_id = True

print(f"Age: {age}, Student: {is_student}, Has ID: {has_id}")
if (age < 18 or is_student) and has_id:
    print("You get a discount!")
else:
    print("Regular price.")


# ==============================================================================
# COMPARISON OPERATORS
# ==============================================================================

print("\n" + "="*70)
print("COMPARISON OPERATORS")
print("="*70)

x = 10
y = 20

print(f"x = {x}, y = {y}\n")

if x == y:
    print("x equals y")
else:
    print("x does not equal y")

if x != y:
    print("x is not equal to y")

if x < y:
    print("x is less than y")

if y > x:
    print("y is greater than x")

if x <= 10:
    print("x is less than or equal to 10")

if y >= 20:
    print("y is greater than or equal to 20")


# ==============================================================================
# MEMBERSHIP OPERATORS
# ==============================================================================

print("\n" + "="*70)
print("MEMBERSHIP OPERATORS (in, not in)")
print("="*70)

vowels = "aeiou"
letter = "a"

print(f"Letter: {letter}, Vowels: {vowels}")
if letter in vowels:
    print(f"'{letter}' is a vowel")

# Check if in a list
fruits = ["apple", "banana", "orange"]
fruit = "banana"

print(f"\nFruit: {fruit}, Available fruits: {fruits}")
if fruit in fruits:
    print(f"{fruit} is available!")

# Check if NOT in
print("\nChecking for 'grape':")
if "grape" not in fruits:
    print("Grape is not available")


# ==============================================================================
# CONDITIONAL EXPRESSIONS (Ternary Operator)
# ==============================================================================

print("\n" + "="*70)
print("CONDITIONAL EXPRESSIONS (One-line if-else)")
print("="*70)

age = 20

# Long form
if age >= 18:
    status = "adult"
else:
    status = "minor"
print(f"Long form - Status: {status}")

# Short form (ternary operator)
status = "adult" if age >= 18 else "minor"
print(f"Short form - Status: {status}")

# Another example
score = 75
result = "PASS" if score >= 50 else "FAIL"
print(f"\nScore: {score}, Result: {result}")


# ==============================================================================
# COMMON PATTERNS
# ==============================================================================

print("\n" + "="*70)
print("COMMON PATTERNS")
print("="*70)

# Pattern 1: Range checking
print("\nPattern 1: Check if number in range")
number = 5
if 1 <= number <= 10:
    print(f"{number} is between 1 and 10")

# Pattern 2: Multiple conditions for same action
print("\nPattern 2: Multiple conditions")
command = "quit"
if command == "exit" or command == "quit" or command == "q":
    print("Exiting program...")

# Better way using 'in'
if command in ["exit", "quit", "q"]:
    print("Exiting program (using 'in')...")

# Pattern 3: Type checking
print("\nPattern 3: Type checking")
value = "123"
if isinstance(value, str):
    print(f"'{value}' is a string")

# Pattern 4: Truthiness
print("\nPattern 4: Truthiness (empty vs non-empty)")
name = "Ron"
if name:  # Non-empty string is True
    print(f"Name is set: {name}")

empty_name = ""
if not empty_name:  # Empty string is False
    print("Name is not set")


# ==============================================================================
# PRACTICE EXERCISES
# ==============================================================================

print("\n" + "="*70)
print("PRACTICE EXERCISES")
print("="*70)

# Exercise 1: Temperature classifier
print("\nExercise 1: Temperature Classifier")
temp = 15
print(f"Temperature: {temp}°C")
if temp < 0:
    print("Freezing")
elif temp < 15:
    print("Cold")
elif temp < 25:
    print("Mild")
else:
    print("Hot")

# Exercise 2: Leap year checker
print("\nExercise 2: Leap Year Checker")
year = 2024
print(f"Year: {year}")
if (year % 4 == 0 and year % 100 != 0) or (year % 400 == 0):
    print("Leap year!")
else:
    print("Not a leap year")

# Exercise 3: Grade calculator
print("\nExercise 3: Grade Calculator")
score = 78
print(f"Score: {score}")
if score < 0 or score > 100:
    print("Invalid score!")
elif score >= 90:
    print("Grade: A")
elif score >= 80:
    print("Grade: B")
elif score >= 70:
    print("Grade: C")
elif score >= 60:
    print("Grade: D")
else:
    print("Grade: F")

# Exercise 4: Login validator
print("\nExercise 4: Login Validator")
username = "student"
password = "pass123"
correct_user = "student"
correct_pass = "pass123"

print(f"Username: {username}, Password: {password}")
if username == correct_user and password == correct_pass:
    print("Login successful! ✓")
elif username != correct_user:
    print("Invalid username! ✗")
else:
    print("Invalid password! ✗")

# Exercise 5: Number classifier
print("\nExercise 5: Number Classifier")
num = -5
print(f"Number: {num}")
if num > 0:
    print("Positive number")
elif num < 0:
    print("Negative number")
else:
    print("Zero")


# ==============================================================================
# TRY IT YOURSELF
# ==============================================================================

print("\n" + "="*70)
print("TRY IT YOURSELF")
print("="*70)

exercises = """
1. Write a program that checks if a number is divisible by both 3 and 5
2. Create a simple calculator that checks which operation to perform
3. Check if a year is in the 21st century (2000-2099)
4. Determine if a triangle is valid (sum of two sides > third side)
5. Create a simple game menu with options 1-4

Try modifying this file and running it again!
"""
print(exercises)

# Your code here:
# TODO: Try the exercises above!
