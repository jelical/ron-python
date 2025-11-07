"""
PYTHON FUNDAMENTALS: Keywords, Operators, Functions, and Reserved Words
==========================================================================

This file explains the key building blocks of Python in a clear way.
Each concept has examples and explanations.
"""

# ==============================================================================
# 1. KEYWORDS (Reserved Words)
# ==============================================================================
"""
KEYWORDS are special words that Python reserves for its own use.
They have specific meanings and you CANNOT use them as variable names.

Think of them like traffic signs - they tell Python what to do.

Examples: if, else, for, while, def, class, return, import, True, False, None
"""

# Example using keywords:
if True:  # 'if' and 'True' are keywords
    print("Keywords control the flow of the program")

for i in range(3):  # 'for' and 'in' are keywords
    pass  # 'pass' is also a keyword (means "do nothing")

def my_function():  # 'def' is a keyword
    return 42  # 'return' is a keyword

# ❌ THIS WOULD BE AN ERROR:
# if = 5  # Error! 'if' is a keyword, can't be used as a variable name


# ==============================================================================
# 2. OPERATORS
# ==============================================================================
"""
OPERATORS are symbols that perform operations on values (operands).
They're like the mathematical symbols you use in math class.

Types of operators:
- Arithmetic: +, -, *, /, //, %, **
- Comparison: ==, !=, <, >, <=, >=
- Logical: and, or, not
- Assignment: =, +=, -=, *=, etc.
"""

# Arithmetic operators
a = 10
b = 3
print(f"Addition: {a} + {b} = {a + b}")  # + is an operator
print(f"Subtraction: {a} - {b} = {a - b}")  # - is an operator
print(f"Multiplication: {a} * {b} = {a * b}")  # * is an operator
print(f"Division: {a} / {b} = {a / b}")  # / is an operator
print(f"Power: {a} ** {b} = {a ** b}")  # ** is an operator

# Comparison operators (return True or False)
x = 5
y = 10
print(f"{x} < {y} is {x < y}")  # < is an operator
print(f"{x} == {y} is {x == y}")  # == is an operator

# Logical operators (work with True/False values)
print(f"True and False = {True and False}")  # 'and' is both a KEYWORD and an OPERATOR
print(f"True or False = {True or False}")  # 'or' is both a KEYWORD and an OPERATOR


# ==============================================================================
# 3. FUNCTIONS
# ==============================================================================
"""
FUNCTIONS are reusable blocks of code that perform a specific task.
They're like recipes - you give them ingredients (arguments) and they
produce a result (return value).

Two types:
- Built-in functions: Already part of Python (print, len, input, etc.)
- User-defined functions: You create them with 'def'
"""

# Built-in functions (Python provides these)
print("Hello")  # print() is a built-in function
length = len("Python")  # len() is a built-in function
number = int("42")  # int() is a built-in function

# User-defined function
def greet(name):  # We define our own function
    """This function greets someone"""
    return f"Hello, {name}!"

result = greet("Ron")  # We call our function
print(result)


# ==============================================================================
# 4. THE BIG DIFFERENCE
# ==============================================================================
"""
Let's clarify the relationships:

RESERVED WORDS = KEYWORDS
- These terms mean the SAME thing
- Special words Python uses for its structure
- You cannot use them as names for your variables

KEYWORDS vs OPERATORS:
- Some keywords ARE operators (and, or, not, in, is)
- Most operators are symbols (+, -, *, /, ==, etc.)
- Keywords control program structure, operators perform actions

FUNCTIONS vs KEYWORDS:
- Keywords are part of Python's syntax (grammar rules)
- Functions are code that does something
- You can create your own functions, but NOT your own keywords
"""

# ==============================================================================
# 5. VISUAL COMPARISON TABLE
# ==============================================================================

print("\n" + "="*70)
print("COMPARISON TABLE")
print("="*70)

comparison = """
┌─────────────────┬──────────────┬─────────────────┬──────────────────┐
│ CATEGORY        │ CAN CREATE?  │ EXAMPLES        │ PURPOSE          │
├─────────────────┼──────────────┼─────────────────┼──────────────────┤
│ Keywords        │ NO           │ if, for, def    │ Control program  │
│ (Reserved Words)│              │ while, return   │ structure        │
├─────────────────┼──────────────┼─────────────────┼──────────────────┤
│ Operators       │ NO (mostly)  │ +, -, *, ==     │ Perform actions  │
│                 │              │ and, or, not    │ on values        │
├─────────────────┼──────────────┼─────────────────┼──────────────────┤
│ Built-in        │ NO           │ print(), len()  │ Do specific      │
│ Functions       │              │ input(), str()  │ tasks            │
├─────────────────┼──────────────┼─────────────────┼──────────────────┤
│ User-defined    │ YES!         │ greet(), add()  │ Your own         │
│ Functions       │              │ calculate()     │ reusable code    │
└─────────────────┴──────────────┴─────────────────┴──────────────────┘
"""
print(comparison)


# ==============================================================================
# 6. COMPLETE LIST OF PYTHON KEYWORDS
# ==============================================================================

import keyword

print("\n" + "="*70)
print(f"All {len(keyword.kwlist)} Python Keywords (Reserved Words):")
print("="*70)
for i, kw in enumerate(keyword.kwlist, 1):
    print(f"{i:2}. {kw:15}", end="  ")
    if i % 3 == 0:  # Print 3 per line
        print()
print("\n")


# ==============================================================================
# 7. PRACTICE EXAMPLES
# ==============================================================================

print("="*70)
print("PRACTICE EXAMPLES - Identify each element")
print("="*70)

# Example 1
if 5 > 3:  # 'if': keyword, '>': operator, '5' and '3': values
    result = 5 + 3  # '=': operator, '+': operator
    print(result)  # 'print': function

# Example 2
for num in range(10):  # 'for', 'in': keywords, 'range': function
    if num % 2 == 0:  # '%', '==': operators, 'if': keyword
        print(f"{num} is even")  # 'print': function

# Example 3
def calculate(x, y):  # 'def': keyword, 'calculate': function name
    return x * y + 10  # 'return': keyword, '*', '+': operators

answer = calculate(5, 3)  # 'calculate': function call, '=': operator


# ==============================================================================
# 8. COMMON MISTAKES TO AVOID
# ==============================================================================

print("\n" + "="*70)
print("COMMON MISTAKES")
print("="*70)

mistakes = """
❌ WRONG: Using keywords as variable names
   for = 5  # Error!
   class = "Python"  # Error!

✅ CORRECT: Use descriptive names instead
   for_count = 5
   class_name = "Python"

❌ WRONG: Confusing operators with functions
   5 + 3  # '+' is an operator, not a function

✅ CORRECT: Understanding the difference
   print(5 + 3)  # print is a function, + is an operator

❌ WRONG: Trying to redefine keywords
   def if():  # Error!
       pass

✅ CORRECT: Choose different names
   def check_condition():
       pass
"""
print(mistakes)


# ==============================================================================
# 9. INTERACTIVE TEST
# ==============================================================================

print("\n" + "="*70)
print("QUICK TEST - Try to identify these:")
print("="*70)

test_questions = """
1. In the code: x = 5 + 3
   - '=' is an __________ (operator)
   - '+' is an __________ (operator)
   - 'x' is a __________ (variable name)

2. In the code: if x > 10:
   - 'if' is a __________ (keyword)
   - '>' is an __________ (operator)

3. In the code: print(len(name))
   - 'print' is a __________ (function)
   - 'len' is a __________ (function)

4. In the code: for i in range(5):
   - 'for' is a __________ (keyword)
   - 'in' is a __________ (keyword)
   - 'range' is a __________ (function)

5. In the code: result = True and False
   - '=' is an __________ (operator)
   - 'True' is a __________ (keyword)
   - 'and' is a __________ (keyword AND operator)
"""
print(test_questions)


# ==============================================================================
# 10. SUMMARY
# ==============================================================================

print("\n" + "="*70)
print("SUMMARY")
print("="*70)

summary = """
KEYWORDS (Reserved Words):
  → Special words Python reserves
  → Control program structure
  → Cannot be used as variable names
  → Example: if, for, while, def, return

OPERATORS:
  → Symbols (or keywords) that perform operations
  → Work on values (operands)
  → Some are symbols (+, -, *), some are keywords (and, or, not)
  → Example: +, -, *, /, ==, and, or

FUNCTIONS:
  → Reusable blocks of code
  → Can be built-in or user-defined
  → Called with parentheses: function_name()
  → Example: print(), len(), your_own_function()

KEY INSIGHT:
  → All keywords are reserved words (same thing!)
  → Some keywords are also operators (and, or, not, in, is)
  → Functions are different - they're executable code
  → You can create functions, but not keywords
"""
print(summary)

print("\n" + "="*70)
print("Happy Learning, Ron! 🐍")
print("="*70)
