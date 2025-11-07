"""
CONCEPT 5: LISTS (Arrays)
==========================

Lists are collections that can store multiple values.
They're ordered, changeable, and allow duplicate values.
"""

print("="*70)
print("LISTS IN PYTHON")
print("="*70)

# ==============================================================================
# CREATING LISTS
# ==============================================================================

print("\n" + "="*70)
print("CREATING LISTS")
print("="*70)

# Empty list
empty = []
print(f"Empty list: {empty}")

# List with values
numbers = [1, 2, 3, 4, 5]
print(f"Numbers: {numbers}")

# List with different types
mixed = [1, "hello", 3.14, True]
print(f"Mixed types: {mixed}")

# List of strings
fruits = ["apple", "banana", "orange"]
print(f"Fruits: {fruits}")

# Nested list (list inside a list)
matrix = [[1, 2, 3], [4, 5, 6], [7, 8, 9]]
print(f"Matrix: {matrix}")

# Using list() function
range_list = list(range(1, 6))
print(f"From range: {range_list}")


# ==============================================================================
# ACCESSING LIST ELEMENTS
# ==============================================================================

print("\n" + "="*70)
print("ACCESSING LIST ELEMENTS (Indexing)")
print("="*70)

colors = ["red", "green", "blue", "yellow", "purple"]
print(f"List: {colors}\n")

print("Index:  0       1        2       3         4")
print("       -5      -4       -3      -2        -1 (negative)\n")

print(f"colors[0] = '{colors[0]}' (first element)")
print(f"colors[2] = '{colors[2]}'")
print(f"colors[-1] = '{colors[-1]}' (last element)")
print(f"colors[-2] = '{colors[-2]}'")

# Length of list
print(f"\nLength of list: {len(colors)}")


# ==============================================================================
# SLICING LISTS
# ==============================================================================

print("\n" + "="*70)
print("SLICING LISTS (Get sublists)")
print("="*70)

numbers = [0, 1, 2, 3, 4, 5, 6, 7, 8, 9]
print(f"List: {numbers}\n")

print(f"numbers[2:5] = {numbers[2:5]} (index 2 to 4)")
print(f"numbers[:4] = {numbers[:4]} (start to index 3)")
print(f"numbers[5:] = {numbers[5:]} (index 5 to end)")
print(f"numbers[:] = {numbers[:]} (entire list)")
print(f"numbers[::2] = {numbers[::2]} (every 2nd element)")
print(f"numbers[::-1] = {numbers[::-1]} (reverse list)")
print(f"numbers[1:7:2] = {numbers[1:7:2]} (from 1 to 6, step 2)")


# ==============================================================================
# MODIFYING LISTS
# ==============================================================================

print("\n" + "="*70)
print("MODIFYING LISTS (Lists are mutable)")
print("="*70)

fruits = ["apple", "banana", "orange"]
print(f"Original: {fruits}")

# Change an element
fruits[1] = "grape"
print(f"After fruits[1] = 'grape': {fruits}")

# Change multiple elements
fruits[0:2] = ["mango", "pear"]
print(f"After fruits[0:2] = ['mango', 'pear']: {fruits}")


# ==============================================================================
# ADDING ELEMENTS
# ==============================================================================

print("\n" + "="*70)
print("ADDING ELEMENTS")
print("="*70)

numbers = [1, 2, 3]
print(f"Original: {numbers}")

# append() - add to end
numbers.append(4)
print(f"After append(4): {numbers}")

# insert() - add at specific position
numbers.insert(0, 0)  # insert 0 at index 0
print(f"After insert(0, 0): {numbers}")

# extend() - add multiple elements
numbers.extend([5, 6, 7])
print(f"After extend([5, 6, 7]): {numbers}")

# Using + operator
more_numbers = numbers + [8, 9]
print(f"After + [8, 9]: {more_numbers}")


# ==============================================================================
# REMOVING ELEMENTS
# ==============================================================================

print("\n" + "="*70)
print("REMOVING ELEMENTS")
print("="*70)

fruits = ["apple", "banana", "orange", "grape", "banana"]
print(f"Original: {fruits}")

# remove() - remove first occurrence of value
fruits.remove("banana")
print(f"After remove('banana'): {fruits}")

# pop() - remove and return element at index
removed = fruits.pop(1)  # remove at index 1
print(f"After pop(1): {fruits}, removed: '{removed}'")

# pop() without index - removes last element
last = fruits.pop()
print(f"After pop(): {fruits}, removed: '{last}'")

# del - delete by index or slice
numbers = [1, 2, 3, 4, 5]
print(f"\nNumbers: {numbers}")
del numbers[0]
print(f"After del numbers[0]: {numbers}")

# clear() - remove all elements
numbers.clear()
print(f"After clear(): {numbers}")


# ==============================================================================
# SEARCHING IN LISTS
# ==============================================================================

print("\n" + "="*70)
print("SEARCHING IN LISTS")
print("="*70)

fruits = ["apple", "banana", "orange", "grape"]
print(f"List: {fruits}\n")

# Check if element exists
print(f"'banana' in fruits: {'banana' in fruits}")
print(f"'mango' in fruits: {'mango' in fruits}")
print(f"'mango' not in fruits: {'mango' not in fruits}")

# Find index of element
index = fruits.index("orange")
print(f"\nIndex of 'orange': {index}")

# Count occurrences
numbers = [1, 2, 3, 2, 4, 2, 5]
count = numbers.count(2)
print(f"\nList: {numbers}")
print(f"Count of 2: {count}")


# ==============================================================================
# SORTING LISTS
# ==============================================================================

print("\n" + "="*70)
print("SORTING LISTS")
print("="*70)

# sort() - sorts the list in place
numbers = [5, 2, 8, 1, 9]
print(f"Original: {numbers}")
numbers.sort()
print(f"After sort(): {numbers}")

numbers.sort(reverse=True)
print(f"After sort(reverse=True): {numbers}")

# sorted() - returns a new sorted list
numbers = [5, 2, 8, 1, 9]
sorted_numbers = sorted(numbers)
print(f"\nOriginal: {numbers}")
print(f"sorted(numbers): {sorted_numbers}")

# Sorting strings
words = ["zebra", "apple", "mango", "banana"]
words.sort()
print(f"\nSorted words: {words}")

# reverse() - reverse the list
numbers = [1, 2, 3, 4, 5]
numbers.reverse()
print(f"\nReversed: {numbers}")


# ==============================================================================
# LIST OPERATIONS
# ==============================================================================

print("\n" + "="*70)
print("LIST OPERATIONS")
print("="*70)

list1 = [1, 2, 3]
list2 = [4, 5, 6]

# Concatenation
combined = list1 + list2
print(f"{list1} + {list2} = {combined}")

# Repetition
repeated = [0] * 5
print(f"[0] * 5 = {repeated}")

# Membership
print(f"2 in {list1}: {2 in list1}")

# Min, Max, Sum
numbers = [3, 1, 4, 1, 5, 9, 2, 6]
print(f"\nNumbers: {numbers}")
print(f"min(): {min(numbers)}")
print(f"max(): {max(numbers)}")
print(f"sum(): {sum(numbers)}")


# ==============================================================================
# COPYING LISTS
# ==============================================================================

print("\n" + "="*70)
print("COPYING LISTS")
print("="*70)

original = [1, 2, 3]
print(f"Original: {original}")

# Wrong way - just creates a reference
reference = original
reference.append(4)
print(f"After reference.append(4):")
print(f"  original: {original} (changed!)")
print(f"  reference: {reference}")

# Right way - create a copy
original = [1, 2, 3]
copy1 = original.copy()
copy2 = original[:]
copy3 = list(original)

copy1.append(4)
print(f"\nAfter copy.append(4):")
print(f"  original: {original} (unchanged)")
print(f"  copy: {copy1}")


# ==============================================================================
# LIST COMPREHENSIONS
# ==============================================================================

print("\n" + "="*70)
print("LIST COMPREHENSIONS (Create lists in one line)")
print("="*70)

# Create a list of squares
squares = [x**2 for x in range(1, 6)]
print(f"Squares of 1-5: {squares}")

# Filter even numbers
numbers = [1, 2, 3, 4, 5, 6, 7, 8, 9, 10]
evens = [x for x in numbers if x % 2 == 0]
print(f"Even numbers: {evens}")

# Transform strings
words = ["hello", "world", "python"]
upper_words = [word.upper() for word in words]
print(f"Uppercase: {upper_words}")


# ==============================================================================
# NESTED LISTS (2D Lists)
# ==============================================================================

print("\n" + "="*70)
print("NESTED LISTS (Lists inside lists)")
print("="*70)

matrix = [
    [1, 2, 3],
    [4, 5, 6],
    [7, 8, 9]
]

print("Matrix:")
for row in matrix:
    print(row)

print(f"\nAccessing elements:")
print(f"matrix[0][0] = {matrix[0][0]} (first row, first column)")
print(f"matrix[1][2] = {matrix[1][2]} (second row, third column)")
print(f"matrix[2][1] = {matrix[2][1]} (third row, second column)")


# ==============================================================================
# PRACTICE EXERCISES
# ==============================================================================

print("\n" + "="*70)
print("PRACTICE EXERCISES")
print("="*70)

# Exercise 1: Shopping list
print("\nExercise 1: Shopping List Manager")
shopping_list = ["milk", "bread", "eggs"]
print(f"Initial list: {shopping_list}")
shopping_list.append("cheese")
shopping_list.append("butter")
print(f"After adding items: {shopping_list}")
shopping_list.remove("bread")
print(f"After removing bread: {shopping_list}")
print(f"Total items: {len(shopping_list)}")

# Exercise 2: Find average
print("\nExercise 2: Calculate Average")
scores = [85, 92, 78, 90, 88]
average = sum(scores) / len(scores)
print(f"Scores: {scores}")
print(f"Average: {average:.2f}")

# Exercise 3: Remove duplicates
print("\nExercise 3: Remove Duplicates")
numbers = [1, 2, 2, 3, 4, 4, 5]
unique = list(set(numbers))  # Convert to set and back to list
unique.sort()
print(f"Original: {numbers}")
print(f"Unique: {unique}")

# Exercise 4: Reverse and sort
print("\nExercise 4: Reverse and Sort")
words = ["zebra", "apple", "mango", "banana"]
print(f"Original: {words}")
print(f"Reversed: {words[::-1]}")
print(f"Sorted: {sorted(words)}")

# Exercise 5: List statistics
print("\nExercise 5: List Statistics")
numbers = [12, 45, 7, 23, 56, 89, 34]
print(f"Numbers: {numbers}")
print(f"Length: {len(numbers)}")
print(f"Minimum: {min(numbers)}")
print(f"Maximum: {max(numbers)}")
print(f"Sum: {sum(numbers)}")
print(f"Average: {sum(numbers)/len(numbers):.2f}")


# ==============================================================================
# TRY IT YOURSELF
# ==============================================================================

print("\n" + "="*70)
print("TRY IT YOURSELF")
print("="*70)

exercises = """
1. Create a list of your favorite movies and add/remove items
2. Create a list of numbers and find all numbers greater than 50
3. Combine two lists and sort them
4. Create a 3x3 matrix and print it row by row
5. Create a list of names and sort them alphabetically

Try modifying this file and running it again!
"""
print(exercises)

# Your code here:
# TODO: Try the exercises above!
