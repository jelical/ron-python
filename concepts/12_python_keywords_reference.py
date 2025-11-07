"""
CONCEPT 12: PYTHON KEYWORDS REFERENCE
======================================

Complete guide to all Python keywords (reserved words).
These are special words that Python uses for its structure.
You CANNOT use them as variable names.
"""

import keyword

print("="*70)
print("PYTHON KEYWORDS COMPLETE REFERENCE")
print("="*70)

# ==============================================================================
# ALL PYTHON KEYWORDS
# ==============================================================================

print("\n" + "="*70)
print(f"PYTHON HAS {len(keyword.kwlist)} KEYWORDS")
print("="*70)

print("\nComplete list:")
for i, kw in enumerate(keyword.kwlist, 1):
    print(f"{i:2}. {kw:15}", end="  ")
    if i % 4 == 0:
        print()
print("\n")


# ==============================================================================
# 1. CONTROL FLOW KEYWORDS
# ==============================================================================

print("="*70)
print("1. CONTROL FLOW KEYWORDS")
print("="*70)

# if, elif, else
print("\n>>> if, elif, else - Conditional statements")
age = 15
if age < 13:
    print("  Child")
elif age < 18:
    print("  Teenager")
else:
    print("  Adult")

# for
print("\n>>> for - Loop through a sequence")
for i in range(3):
    print(f"  Count: {i}")

# while
print("\n>>> while - Loop while condition is True")
count = 0
while count < 3:
    print(f"  While count: {count}")
    count += 1

# break
print("\n>>> break - Exit loop early")
for i in range(10):
    if i == 3:
        print(f"  Breaking at {i}")
        break
    print(f"  {i}")

# continue
print("\n>>> continue - Skip to next iteration")
for i in range(5):
    if i == 2:
        continue
    print(f"  {i}")

# pass
print("\n>>> pass - Do nothing (placeholder)")
for i in range(3):
    if i == 1:
        pass  # TODO: implement this later
    print(f"  {i}")


# ==============================================================================
# 2. FUNCTION AND CLASS KEYWORDS
# ==============================================================================

print("\n" + "="*70)
print("2. FUNCTION AND CLASS KEYWORDS")
print("="*70)

# def
print("\n>>> def - Define a function")
def greet(name):
    return f"Hello, {name}!"

print(f"  {greet('Ron')}")

# return
print("\n>>> return - Return value from function")
def add(a, b):
    return a + b  # Return the result

result = add(5, 3)
print(f"  5 + 3 = {result}")

# lambda
print("\n>>> lambda - Anonymous (unnamed) function")
square = lambda x: x ** 2
print(f"  square(5) = {square(5)}")

# class
print("\n>>> class - Define a class")
class Dog:
    def __init__(self, name):
        self.name = name

    def bark(self):
        return f"{self.name} says Woof!"

my_dog = Dog("Buddy")
print(f"  {my_dog.bark()}")

# yield
print("\n>>> yield - Create a generator (returns values one at a time)")
def count_up_to(n):
    count = 1
    while count <= n:
        yield count
        count += 1

print("  Generator output:", list(count_up_to(5)))


# ==============================================================================
# 3. BOOLEAN AND LOGICAL KEYWORDS
# ==============================================================================

print("\n" + "="*70)
print("3. BOOLEAN AND LOGICAL KEYWORDS")
print("="*70)

# True, False
print("\n>>> True, False - Boolean values")
is_sunny = True
is_raining = False
print(f"  is_sunny = {is_sunny}")
print(f"  is_raining = {is_raining}")

# and
print("\n>>> and - Both conditions must be True")
print(f"  True and True = {True and True}")
print(f"  True and False = {True and False}")

# or
print("\n>>> or - At least one condition must be True")
print(f"  True or False = {True or False}")
print(f"  False or False = {False or False}")

# not
print("\n>>> not - Reverse True/False")
print(f"  not True = {not True}")
print(f"  not False = {not False}")

# None
print("\n>>> None - Represents 'no value' or 'nothing'")
result = None
print(f"  result = {result}")
print(f"  result is None: {result is None}")


# ==============================================================================
# 4. MEMBERSHIP AND IDENTITY KEYWORDS
# ==============================================================================

print("\n" + "="*70)
print("4. MEMBERSHIP AND IDENTITY KEYWORDS")
print("="*70)

# in
print("\n>>> in - Check if value is in a sequence")
fruits = ["apple", "banana", "orange"]
print(f"  'banana' in {fruits}: {'banana' in fruits}")
print(f"  'grape' in {fruits}: {'grape' in fruits}")

# not in
print("\n>>> not in - Check if value is NOT in sequence")
print(f"  'grape' not in {fruits}: {'grape' not in fruits}")

# is
print("\n>>> is - Check if two variables refer to same object")
a = [1, 2, 3]
b = a
c = [1, 2, 3]
print(f"  a is b: {a is b} (same object)")
print(f"  a is c: {a is c} (different objects, same values)")

# is not
print("\n>>> is not - Check if NOT the same object")
print(f"  a is not c: {a is not c}")


# ==============================================================================
# 5. EXCEPTION HANDLING KEYWORDS
# ==============================================================================

print("\n" + "="*70)
print("5. EXCEPTION HANDLING KEYWORDS")
print("="*70)

# try, except
print("\n>>> try, except - Handle errors")
try:
    result = 10 / 2
    print(f"  Division result: {result}")
except ZeroDivisionError:
    print("  Cannot divide by zero!")

# else (with try)
print("\n>>> else - Runs if no exception occurred")
try:
    result = 10 / 2
except ZeroDivisionError:
    print("  Error!")
else:
    print(f"  Success! Result: {result}")

# finally
print("\n>>> finally - Always runs (error or not)")
try:
    result = 10 / 2
except ZeroDivisionError:
    print("  Error!")
finally:
    print("  This always runs (cleanup code)")

# raise
print("\n>>> raise - Raise an exception")
def check_age(age):
    if age < 0:
        raise ValueError("Age cannot be negative!")
    return age

try:
    check_age(-5)
except ValueError as e:
    print(f"  Caught error: {e}")

# assert
print("\n>>> assert - Test if condition is True (debugging)")
x = 10
assert x > 0, "x must be positive"
print(f"  Assertion passed: x = {x}")


# ==============================================================================
# 6. IMPORT AND MODULE KEYWORDS
# ==============================================================================

print("\n" + "="*70)
print("6. IMPORT AND MODULE KEYWORDS")
print("="*70)

# import
print("\n>>> import - Import a module")
import math
print(f"  math.pi = {math.pi}")

# from
print("\n>>> from - Import specific items from module")
from datetime import datetime
print(f"  Current time: {datetime.now().strftime('%H:%M:%S')}")

# as
print("\n>>> as - Give module/item an alias")
import random as rnd
print(f"  Random number: {rnd.randint(1, 10)}")


# ==============================================================================
# 7. CONTEXT MANAGER KEYWORD
# ==============================================================================

print("\n" + "="*70)
print("7. CONTEXT MANAGER KEYWORD")
print("="*70)

# with
print("\n>>> with - Context manager (auto cleanup)")
print("  Using 'with' to handle files safely:")

# Create a test file
with open("test_with.txt", "w") as file:
    file.write("Testing 'with' keyword\n")
    print("  ✓ File written")

# Read the file
with open("test_with.txt", "r") as file:
    content = file.read()
    print(f"  ✓ File content: {content.strip()}")

# File automatically closed after 'with' block
print("  ✓ File automatically closed!")

# Cleanup
import os
os.remove("test_with.txt")


# ==============================================================================
# 8. DELETION KEYWORD
# ==============================================================================

print("\n" + "="*70)
print("8. DELETION KEYWORD")
print("="*70)

# del
print("\n>>> del - Delete variables or items")
x = 10
print(f"  x = {x}")
del x
print("  After 'del x', x no longer exists")

my_list = [1, 2, 3, 4, 5]
print(f"  List: {my_list}")
del my_list[0]
print(f"  After 'del my_list[0]': {my_list}")


# ==============================================================================
# 9. GLOBAL AND LOCAL SCOPE KEYWORDS
# ==============================================================================

print("\n" + "="*70)
print("9. SCOPE KEYWORDS")
print("="*70)

# global
print("\n>>> global - Access global variable from function")
counter = 0

def increment():
    global counter  # Modify global variable
    counter += 1

increment()
increment()
print(f"  Counter after 2 increments: {counter}")

# nonlocal
print("\n>>> nonlocal - Access variable from outer function")
def outer():
    count = 0

    def inner():
        nonlocal count  # Access outer function's variable
        count += 1

    inner()
    inner()
    return count

result = outer()
print(f"  Result from nested functions: {result}")


# ==============================================================================
# 10. ASYNC PROGRAMMING KEYWORDS (Advanced)
# ==============================================================================

print("\n" + "="*70)
print("10. ASYNC PROGRAMMING KEYWORDS (Advanced)")
print("="*70)

explanation = """
These keywords are for advanced asynchronous programming:

>>> async - Define asynchronous function
>>> await - Wait for async operation to complete

Example structure (won't run without async event loop):

async def fetch_data():
    await some_async_operation()
    return data

These are used for:
- Web scraping
- API calls
- Concurrent operations
- Network programming

You'll learn these later when you're more advanced!
"""
print(explanation)


# ==============================================================================
# KEYWORDS SUMMARY TABLE
# ==============================================================================

print("\n" + "="*70)
print("KEYWORDS SUMMARY BY CATEGORY")
print("="*70)

summary = """
┌─────────────────────┬──────────────────────────────────────┐
│ CATEGORY            │ KEYWORDS                             │
├─────────────────────┼──────────────────────────────────────┤
│ Control Flow        │ if, elif, else, for, while,          │
│                     │ break, continue, pass                │
├─────────────────────┼──────────────────────────────────────┤
│ Functions & Classes │ def, return, lambda, class, yield    │
├─────────────────────┼──────────────────────────────────────┤
│ Boolean & Logic     │ True, False, and, or, not, None      │
├─────────────────────┼──────────────────────────────────────┤
│ Membership          │ in, not in, is, is not               │
├─────────────────────┼──────────────────────────────────────┤
│ Exception Handling  │ try, except, else, finally,          │
│                     │ raise, assert                        │
├─────────────────────┼──────────────────────────────────────┤
│ Imports             │ import, from, as                     │
├─────────────────────┼──────────────────────────────────────┤
│ Context Manager     │ with                                 │
├─────────────────────┼──────────────────────────────────────┤
│ Other               │ del, global, nonlocal                │
├─────────────────────┼──────────────────────────────────────┤
│ Advanced (Async)    │ async, await                         │
└─────────────────────┴──────────────────────────────────────┘
"""
print(summary)


# ==============================================================================
# MOST COMMONLY USED KEYWORDS
# ==============================================================================

print("\n" + "="*70)
print("MOST COMMONLY USED KEYWORDS (Learn These First!)")
print("="*70)

common = """
TOP 15 KEYWORDS YOU'LL USE MOST:

1.  if, elif, else    - Making decisions
2.  for, while        - Loops
3.  def, return       - Functions
4.  True, False       - Boolean values
5.  and, or, not      - Logic
6.  in                - Membership testing
7.  import, from      - Using modules
8.  class             - Creating objects

Learn these first, then expand to others!
"""
print(common)


# ==============================================================================
# PRACTICE EXERCISES
# ==============================================================================

print("\n" + "="*70)
print("PRACTICE EXERCISES")
print("="*70)

# Exercise 1: Identify keywords
print("\nExercise 1: Count keywords in code")
code = "if x > 0 and y < 10: return True else: return False"
keywords_in_code = [word for word in code.split() if keyword.iskeyword(word.strip(':'))]
print(f"  Code: {code}")
print(f"  Keywords found: {keywords_in_code}")

# Exercise 2: Check if word is keyword
print("\nExercise 2: Check if word is a keyword")
words = ["if", "hello", "for", "variable", "return", "myfunction"]
for word in words:
    is_kw = keyword.iskeyword(word)
    print(f"  '{word}' is keyword: {is_kw}")

# Exercise 3: Try using keyword as variable (commented out)
print("\nExercise 3: Why you can't use keywords as variables")
print("  Try uncommenting this code to see the error:")
print("  # for = 5  # SyntaxError!")
print("  # class = 'Python'  # SyntaxError!")
print("  Use descriptive names instead: for_count = 5")


# ==============================================================================
# KEYWORD vs BUILT-IN FUNCTIONS
# ==============================================================================

print("\n" + "="*70)
print("KEYWORDS vs BUILT-IN FUNCTIONS")
print("="*70)

comparison = """
IMPORTANT DISTINCTION:

KEYWORDS (Reserved Words):
- Part of Python syntax
- CANNOT be used as names
- Examples: if, for, while, def, class
- Total: 35 keywords

BUILT-IN FUNCTIONS:
- Pre-defined functions
- CAN be overridden (but shouldn't!)
- Examples: print(), len(), input(), range()
- Not reserved words

Example:
✅ Keyword: if x > 0:  (CANNOT change 'if')
⚠️  Built-in: print = "hello"  (Can do this, but DON'T!)
"""
print(comparison)

# Show it's technically possible (but bad practice!)
print("\nDemonstration (DON'T DO THIS!):")
original_print = print
# print = "I broke print!"  # Bad idea!
# print(print)  # Would cause error
original_print("  Built-ins CAN be overridden (but shouldn't be!)")


# ==============================================================================
# TRY IT YOURSELF
# ==============================================================================

print("\n" + "="*70)
print("TRY IT YOURSELF")
print("="*70)

exercises = """
1. Write code that uses at least 5 different keywords
2. Create a function that uses try/except/finally
3. Use 'with' to read a file
4. Write a class with __init__ and a method
5. Use 'if', 'elif', 'else' with 'and'/'or' operators

Try modifying this file and running it again!
"""
print(exercises)

# Your code here:
# TODO: Try the exercises above!


# ==============================================================================
# QUICK REFERENCE CARD
# ==============================================================================

print("\n" + "="*70)
print("QUICK REFERENCE CARD - Print and Keep!")
print("="*70)

reference = """
╔════════════════════════════════════════════════════════════════╗
║             PYTHON KEYWORDS QUICK REFERENCE                    ║
╠════════════════════════════════════════════════════════════════╣
║ CONTROL FLOW                                                   ║
║   if/elif/else  - Conditions    │  for/while - Loops          ║
║   break/continue - Loop control │  pass - Do nothing          ║
╠════════════════════════════════════════════════════════════════╣
║ FUNCTIONS                                                      ║
║   def - Define function         │  return - Return value      ║
║   lambda - Anonymous function   │  yield - Generator          ║
╠════════════════════════════════════════════════════════════════╣
║ LOGIC                                                          ║
║   True/False - Booleans         │  None - No value            ║
║   and/or/not - Logic operators  │  is/is not - Identity       ║
║   in/not in - Membership        │                             ║
╠════════════════════════════════════════════════════════════════╣
║ EXCEPTIONS                                                     ║
║   try/except - Handle errors    │  finally - Always run       ║
║   raise - Throw error           │  assert - Test condition    ║
╠════════════════════════════════════════════════════════════════╣
║ OTHER                                                          ║
║   class - Define class          │  import/from/as - Modules   ║
║   with - Context manager        │  del - Delete               ║
║   global/nonlocal - Scope       │  async/await - Async        ║
╚════════════════════════════════════════════════════════════════╝
"""
print(reference)

print("\n" + "="*70)
print("END OF KEYWORDS REFERENCE")
print("="*70)
