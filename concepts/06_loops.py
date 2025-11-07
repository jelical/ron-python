"""
CONCEPT 6: LOOPS (for and while)
=================================

Loops let you repeat code multiple times.
They're essential for working with collections and repetitive tasks.
"""

print("="*70)
print("LOOPS IN PYTHON")
print("="*70)

# ==============================================================================
# THE for LOOP
# ==============================================================================

print("\n" + "="*70)
print("THE for LOOP (Iterate over sequences)")
print("="*70)

# Loop through a list
print("Looping through a list:")
fruits = ["apple", "banana", "orange"]
for fruit in fruits:
    print(f"  {fruit}")

# Loop through a string
print("\nLooping through a string:")
word = "Python"
for letter in word:
    print(f"  {letter}")

# Loop through a range
print("\nLooping through range(5):")
for i in range(5):
    print(f"  {i}")

print("\nLooping through range(1, 6):")
for i in range(1, 6):
    print(f"  {i}")

print("\nLooping through range(0, 10, 2):")
for i in range(0, 10, 2):  # start, stop, step
    print(f"  {i}")


# ==============================================================================
# THE while LOOP
# ==============================================================================

print("\n" + "="*70)
print("THE while LOOP (Repeat while condition is True)")
print("="*70)

# Basic while loop
print("Count from 1 to 5:")
count = 1
while count <= 5:
    print(f"  Count: {count}")
    count += 1

# While with condition
print("\nDouble until > 100:")
number = 1
while number <= 100:
    print(f"  {number}")
    number *= 2


# ==============================================================================
# LOOP CONTROL: break
# ==============================================================================

print("\n" + "="*70)
print("BREAK - Exit loop early")
print("="*70)

# Break in for loop
print("Find first number divisible by 7:")
for i in range(1, 100):
    if i % 7 == 0:
        print(f"  Found: {i}")
        break

# Break in while loop
print("\nPassword attempts (max 3):")
attempts = 0
max_attempts = 3
correct_password = "secret"

while attempts < max_attempts:
    password = "wrong" if attempts < 2 else "secret"  # Simulate input
    attempts += 1
    print(f"  Attempt {attempts}: {password}")

    if password == correct_password:
        print("  Login successful! ✓")
        break
else:
    print("  Too many failed attempts! ✗")


# ==============================================================================
# LOOP CONTROL: continue
# ==============================================================================

print("\n" + "="*70)
print("CONTINUE - Skip to next iteration")
print("="*70)

# Skip even numbers
print("Print odd numbers from 1-10:")
for i in range(1, 11):
    if i % 2 == 0:
        continue  # Skip even numbers
    print(f"  {i}")

# Skip specific values
print("\nPrint numbers except 3 and 7:")
for i in range(1, 11):
    if i == 3 or i == 7:
        continue
    print(f"  {i}")


# ==============================================================================
# NESTED LOOPS
# ==============================================================================

print("\n" + "="*70)
print("NESTED LOOPS (Loops inside loops)")
print("="*70)

# Multiplication table
print("3x3 Multiplication Table:")
for i in range(1, 4):
    for j in range(1, 4):
        result = i * j
        print(f"  {i} × {j} = {result}")
    print()  # Empty line after each row

# Pattern printing
print("Pattern:")
for i in range(1, 6):
    for j in range(i):
        print("*", end=" ")
    print()  # New line


# ==============================================================================
# LOOPING WITH enumerate()
# ==============================================================================

print("\n" + "="*70)
print("enumerate() - Get index and value")
print("="*70)

fruits = ["apple", "banana", "orange"]

# Without enumerate
print("Without enumerate:")
for i in range(len(fruits)):
    print(f"  {i}: {fruits[i]}")

# With enumerate (better)
print("\nWith enumerate:")
for index, fruit in enumerate(fruits):
    print(f"  {index}: {fruit}")

# Start counting from 1
print("\nWith enumerate(start=1):")
for index, fruit in enumerate(fruits, start=1):
    print(f"  {index}: {fruit}")


# ==============================================================================
# LOOPING WITH zip()
# ==============================================================================

print("\n" + "="*70)
print("zip() - Loop through multiple lists together")
print("="*70)

names = ["Alice", "Bob", "Charlie"]
ages = [25, 30, 35]
cities = ["New York", "London", "Tokyo"]

print("Combining three lists:")
for name, age, city in zip(names, ages, cities):
    print(f"  {name} is {age} years old and lives in {city}")


# ==============================================================================
# LOOP with else
# ==============================================================================

print("\n" + "="*70)
print("else CLAUSE - Runs if loop completes normally")
print("="*70)

# else with for loop
print("Search for number 15:")
numbers = [1, 3, 5, 7, 9]
for num in numbers:
    if num == 15:
        print(f"  Found {num}!")
        break
else:
    print("  15 not found in the list")

# else with while loop
print("\nCount to 3:")
count = 1
while count <= 3:
    print(f"  {count}")
    count += 1
else:
    print("  Counting complete!")


# ==============================================================================
# RANGE FUNCTION
# ==============================================================================

print("\n" + "="*70)
print("range() FUNCTION")
print("="*70)

# range(stop)
print("range(5):", list(range(5)))

# range(start, stop)
print("range(2, 7):", list(range(2, 7)))

# range(start, stop, step)
print("range(0, 10, 2):", list(range(0, 10, 2)))
print("range(10, 0, -1):", list(range(10, 0, -1)))

# Using range for countdown
print("\nCountdown:")
for i in range(5, 0, -1):
    print(f"  {i}...")
print("  Blast off! 🚀")


# ==============================================================================
# LIST COMPREHENSIONS (Alternative to loops)
# ==============================================================================

print("\n" + "="*70)
print("LIST COMPREHENSIONS (Compact loops)")
print("="*70)

# Traditional loop
print("Traditional loop - squares:")
squares = []
for i in range(1, 6):
    squares.append(i ** 2)
print(f"  {squares}")

# List comprehension
print("\nList comprehension - squares:")
squares = [i**2 for i in range(1, 6)]
print(f"  {squares}")

# With condition
print("\nEven numbers from 1-10:")
evens = [i for i in range(1, 11) if i % 2 == 0]
print(f"  {evens}")

# Transform strings
print("\nUppercase words:")
words = ["hello", "world", "python"]
upper = [word.upper() for word in words]
print(f"  {upper}")


# ==============================================================================
# INFINITE LOOPS (Be Careful!)
# ==============================================================================

print("\n" + "="*70)
print("INFINITE LOOPS (Use with break!)")
print("="*70)

info = """
⚠️ CAUTION: Infinite loops run forever unless broken!

Example pattern:
while True:
    # Do something
    if condition:
        break  # Exit the loop

Common use: Menu systems, game loops, server loops
"""
print(info)

# Safe infinite loop with break
print("Menu example:")
count = 0
while True:
    count += 1
    print(f"  Menu iteration {count}")
    if count >= 3:
        print("  User selected 'Exit'")
        break


# ==============================================================================
# COMMON LOOP PATTERNS
# ==============================================================================

print("\n" + "="*70)
print("COMMON LOOP PATTERNS")
print("="*70)

# Pattern 1: Sum of numbers
print("\nPattern 1: Sum of numbers 1-10")
total = 0
for i in range(1, 11):
    total += i
print(f"  Sum: {total}")

# Pattern 2: Find maximum
print("\nPattern 2: Find maximum")
numbers = [3, 7, 2, 9, 4]
maximum = numbers[0]
for num in numbers:
    if num > maximum:
        maximum = num
print(f"  Numbers: {numbers}")
print(f"  Maximum: {maximum}")

# Pattern 3: Count occurrences
print("\nPattern 3: Count occurrences")
text = "hello world"
count = 0
for char in text:
    if char == 'o':
        count += 1
print(f"  Text: '{text}'")
print(f"  Count of 'o': {count}")

# Pattern 4: Build a string
print("\nPattern 4: Build a string")
words = ["Hello", "Python", "World"]
sentence = ""
for word in words:
    sentence += word + " "
print(f"  Sentence: '{sentence.strip()}'")

# Better way (using join)
sentence = " ".join(words)
print(f"  Better way: '{sentence}'")


# ==============================================================================
# PRACTICE EXERCISES
# ==============================================================================

print("\n" + "="*70)
print("PRACTICE EXERCISES")
print("="*70)

# Exercise 1: Print multiplication table
print("\nExercise 1: 5 Times Table")
number = 5
for i in range(1, 11):
    result = number * i
    print(f"  {number} × {i} = {result}")

# Exercise 2: Sum of even numbers
print("\nExercise 2: Sum of even numbers 1-20")
total = 0
for i in range(2, 21, 2):
    total += i
print(f"  Sum: {total}")

# Exercise 3: Reverse a string
print("\nExercise 3: Reverse a string")
word = "Python"
reversed_word = ""
for char in word:
    reversed_word = char + reversed_word
print(f"  Original: {word}")
print(f"  Reversed: {reversed_word}")

# Exercise 4: Count vowels
print("\nExercise 4: Count vowels")
text = "Hello World"
vowels = "aeiouAEIOU"
count = 0
for char in text:
    if char in vowels:
        count += 1
print(f"  Text: '{text}'")
print(f"  Vowel count: {count}")

# Exercise 5: Factorial
print("\nExercise 5: Calculate factorial")
n = 5
factorial = 1
for i in range(1, n + 1):
    factorial *= i
print(f"  {n}! = {factorial}")

# Exercise 6: FizzBuzz
print("\nExercise 6: FizzBuzz (1-15)")
for i in range(1, 16):
    if i % 3 == 0 and i % 5 == 0:
        print(f"  {i}: FizzBuzz")
    elif i % 3 == 0:
        print(f"  {i}: Fizz")
    elif i % 5 == 0:
        print(f"  {i}: Buzz")
    else:
        print(f"  {i}")


# ==============================================================================
# TRY IT YOURSELF
# ==============================================================================

print("\n" + "="*70)
print("TRY IT YOURSELF")
print("="*70)

exercises = """
1. Print all numbers from 1 to 100 that are divisible by 3
2. Create a program that finds the average of numbers in a list
3. Print a pyramid pattern with asterisks
4. Count how many times each letter appears in a word
5. Generate the first 10 numbers of the Fibonacci sequence

Try modifying this file and running it again!
"""
print(exercises)

# Your code here:
# TODO: Try the exercises above!
