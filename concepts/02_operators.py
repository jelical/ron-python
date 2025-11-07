"""
CONCEPT 2: OPERATORS
====================

Operators are symbols that perform operations on values.
They're like the buttons on a calculator.
"""

print("="*70)
print("OPERATORS IN PYTHON")
print("="*70)

# ==============================================================================
# ARITHMETIC OPERATORS
# ==============================================================================

print("\n" + "="*70)
print("ARITHMETIC OPERATORS")
print("="*70)

a = 15
b = 4

print(f"\na = {a}, b = {b}\n")
print(f"Addition:       {a} + {b} = {a + b}")
print(f"Subtraction:    {a} - {b} = {a - b}")
print(f"Multiplication: {a} * {b} = {a * b}")
print(f"Division:       {a} / {b} = {a / b}")  # Always returns float
print(f"Floor Division: {a} // {b} = {a // b}")  # Returns integer (rounds down)
print(f"Modulus:        {a} % {b} = {a % b}")  # Remainder
print(f"Exponent:       {a} ** {b} = {a ** b}")  # Power (a to the power of b)

# Practical examples
print("\n💡 Practical Examples:")
print(f"Check if number is even: 10 % 2 = {10 % 2} (0 means even)")
print(f"Check if number is odd:  11 % 2 = {11 % 2} (1 means odd)")
print(f"Calculate area: 5 * 5 = {5 * 5} square units")


# ==============================================================================
# COMPARISON OPERATORS
# ==============================================================================

print("\n" + "="*70)
print("COMPARISON OPERATORS (Return True or False)")
print("="*70)

x = 10
y = 20

print(f"\nx = {x}, y = {y}\n")
print(f"Equal to:              {x} == {y} is {x == y}")
print(f"Not equal to:          {x} != {y} is {x != y}")
print(f"Greater than:          {x} > {y} is {x > y}")
print(f"Less than:             {x} < {y} is {x < y}")
print(f"Greater or equal to:   {x} >= {y} is {x >= y}")
print(f"Less or equal to:      {x} <= {y} is {x <= y}")

# Common mistake: = vs ==
print("\n⚠️ IMPORTANT:")
print("= is assignment:  x = 5  (store 5 in x)")
print("== is comparison: x == 5 (check if x equals 5)")


# ==============================================================================
# LOGICAL OPERATORS
# ==============================================================================

print("\n" + "="*70)
print("LOGICAL OPERATORS (Work with True/False)")
print("="*70)

print("\n'and' operator (both must be True):")
print(f"True and True = {True and True}")
print(f"True and False = {True and False}")
print(f"False and False = {False and False}")

print("\n'or' operator (at least one must be True):")
print(f"True or True = {True or True}")
print(f"True or False = {True or False}")
print(f"False or False = {False or False}")

print("\n'not' operator (reverses True/False):")
print(f"not True = {not True}")
print(f"not False = {not False}")

# Practical example
age = 16
has_license = True
print(f"\n💡 Practical Example:")
print(f"Age: {age}, Has license: {has_license}")
print(f"Can drive? (age >= 16 and has_license): {age >= 16 and has_license}")


# ==============================================================================
# ASSIGNMENT OPERATORS
# ==============================================================================

print("\n" + "="*70)
print("ASSIGNMENT OPERATORS (Shorthand)")
print("="*70)

count = 10
print(f"Starting count: {count}")

count = count + 5
print(f"After count = count + 5: {count}")

# Shorthand versions
count = 10  # Reset
count += 5  # Same as: count = count + 5
print(f"After count += 5: {count}")

count -= 3  # Same as: count = count - 3
print(f"After count -= 3: {count}")

count *= 2  # Same as: count = count * 2
print(f"After count *= 2: {count}")

count //= 4  # Same as: count = count // 4
print(f"After count //= 4: {count}")

# All assignment operators
print("\n📝 All Assignment Operators:")
operators = """
=   Simple assignment:       x = 5
+=  Add and assign:          x += 3  (x = x + 3)
-=  Subtract and assign:     x -= 3  (x = x - 3)
*=  Multiply and assign:     x *= 3  (x = x * 3)
/=  Divide and assign:       x /= 3  (x = x / 3)
//= Floor divide and assign: x //= 3 (x = x // 3)
%=  Modulus and assign:      x %= 3  (x = x % 3)
**= Exponent and assign:     x **= 3 (x = x ** 3)
"""
print(operators)


# ==============================================================================
# MEMBERSHIP OPERATORS
# ==============================================================================

print("\n" + "="*70)
print("MEMBERSHIP OPERATORS (Check if value is in a sequence)")
print("="*70)

text = "Hello Python"
numbers = [1, 2, 3, 4, 5]

print(f"Text: '{text}'")
print(f"'Python' in text: {'Python' in text}")
print(f"'Java' in text: {'Java' in text}")
print(f"'Java' not in text: {'Java' not in text}")

print(f"\nNumbers: {numbers}")
print(f"3 in numbers: {3 in numbers}")
print(f"10 in numbers: {10 in numbers}")


# ==============================================================================
# IDENTITY OPERATORS
# ==============================================================================

print("\n" + "="*70)
print("IDENTITY OPERATORS (Check if same object in memory)")
print("="*70)

a = [1, 2, 3]
b = [1, 2, 3]
c = a

print(f"a = {a}")
print(f"b = {b}")
print(f"c = a (c points to same list as a)")

print(f"\na == b (same values?): {a == b}")
print(f"a is b (same object?): {a is b}")
print(f"a is c (same object?): {a is c}")

# Most common use: checking for None
result = None
print(f"\nresult is None: {result is None}")
print(f"result is not None: {result is not None}")


# ==============================================================================
# OPERATOR PRECEDENCE
# ==============================================================================

print("\n" + "="*70)
print("OPERATOR PRECEDENCE (Order of Operations)")
print("="*70)

precedence = """
Priority (High to Low):
1. **                  (Exponentiation)
2. *, /, //, %        (Multiplication, Division)
3. +, -               (Addition, Subtraction)
4. ==, !=, <, >, <=, >= (Comparison)
5. not                (Logical NOT)
6. and                (Logical AND)
7. or                 (Logical OR)

Use parentheses () to make order clear!
"""
print(precedence)

# Examples
result1 = 2 + 3 * 4
result2 = (2 + 3) * 4

print(f"\n2 + 3 * 4 = {result1} (multiplication first)")
print(f"(2 + 3) * 4 = {result2} (parentheses first)")

result3 = 10 > 5 and 20 < 30
print(f"10 > 5 and 20 < 30 = {result3}")


# ==============================================================================
# PRACTICE EXERCISES
# ==============================================================================

print("\n" + "="*70)
print("PRACTICE EXERCISES")
print("="*70)

# Exercise 1: Temperature converter
print("\nExercise 1: Temperature Converter")
celsius = 25
fahrenheit = (celsius * 9/5) + 32
print(f"{celsius}°C = {fahrenheit}°F")

# Exercise 2: Even or odd checker
print("\nExercise 2: Check if number is even or odd")
number = 17
is_even = number % 2 == 0
print(f"{number} is even: {is_even}")
print(f"{number} is odd: {not is_even}")

# Exercise 3: Age validator
print("\nExercise 3: Age Validator")
age = 15
can_vote = age >= 18
can_drive = age >= 16
print(f"Age: {age}")
print(f"Can vote (age >= 18): {can_vote}")
print(f"Can drive (age >= 16): {can_drive}")

# Exercise 4: Rectangle calculator
print("\nExercise 4: Rectangle Calculator")
length = 10
width = 5
area = length * width
perimeter = 2 * (length + width)
print(f"Length: {length}, Width: {width}")
print(f"Area: {area}")
print(f"Perimeter: {perimeter}")


# ==============================================================================
# TRY IT YOURSELF
# ==============================================================================

print("\n" + "="*70)
print("TRY IT YOURSELF")
print("="*70)

exercises = """
1. Calculate the result of: (10 + 5) * 3 - 8 / 2
2. Check if the number 24 is divisible by both 3 and 4
3. Compare two numbers and print which one is larger
4. Create a calculator that adds two numbers
5. Check if a word contains the letter 'a'

Try modifying this file and running it again!
"""
print(exercises)

# Your code here:
# TODO: Try the exercises above!
