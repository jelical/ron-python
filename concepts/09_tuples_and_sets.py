"""
CONCEPT 9: TUPLES AND SETS
===========================

TUPLES: Immutable ordered collections (can't be changed)
SETS: Unordered collections of unique values (no duplicates)
"""

print("="*70)
print("TUPLES AND SETS IN PYTHON")
print("="*70)

# ==============================================================================
# TUPLES - IMMUTABLE SEQUENCES
# ==============================================================================

print("\n" + "="*70)
print("TUPLES (Immutable ordered collections)")
print("="*70)

# Creating tuples
empty_tuple = ()
single_tuple = (42,)  # Note the comma!
coordinates = (10, 20)
rgb = (255, 128, 0)
mixed = (1, "hello", 3.14, True)

print(f"Empty tuple: {empty_tuple}")
print(f"Single element: {single_tuple}")
print(f"Coordinates: {coordinates}")
print(f"RGB: {rgb}")
print(f"Mixed types: {mixed}")

# Without parentheses (tuple packing)
point = 5, 10, 15
print(f"\nTuple packing: {point}")

# Tuple unpacking
x, y, z = point
print(f"Unpacking: x={x}, y={y}, z={z}")


# ==============================================================================
# ACCESSING TUPLE ELEMENTS
# ==============================================================================

print("\n" + "="*70)
print("ACCESSING TUPLE ELEMENTS")
print("="*70)

colors = ("red", "green", "blue", "yellow")
print(f"Tuple: {colors}\n")

print(f"colors[0] = '{colors[0]}'")
print(f"colors[-1] = '{colors[-1]}'")
print(f"colors[1:3] = {colors[1:3]}")
print(f"len(colors) = {len(colors)}")

# Looping through tuple
print("\nLoop through tuple:")
for color in colors:
    print(f"  {color}")


# ==============================================================================
# TUPLE METHODS
# ==============================================================================

print("\n" + "="*70)
print("TUPLE METHODS")
print("="*70)

numbers = (1, 2, 3, 2, 4, 2, 5)
print(f"Tuple: {numbers}\n")

# count() - count occurrences
count = numbers.count(2)
print(f"count(2) = {count}")

# index() - find first occurrence
index = numbers.index(3)
print(f"index(3) = {index}")

# Check membership
print(f"4 in numbers = {4 in numbers}")
print(f"10 in numbers = {10 in numbers}")


# ==============================================================================
# WHY USE TUPLES?
# ==============================================================================

print("\n" + "="*70)
print("WHY USE TUPLES?")
print("="*70)

info = """
1. IMMUTABILITY: Can't be changed (safer for constant data)
   - Dates: (2024, 1, 15)
   - Coordinates: (latitude, longitude)
   - RGB colors: (255, 128, 0)

2. PERFORMANCE: Faster than lists

3. DICTIONARY KEYS: Can be used as keys (lists can't)

4. RETURN MULTIPLE VALUES: Functions often return tuples
"""
print(info)

# Example: Function returning tuple
def get_min_max_avg(numbers):
    """Return min, max, and average"""
    return min(numbers), max(numbers), sum(numbers)/len(numbers)

nums = [10, 20, 30, 40, 50]
minimum, maximum, average = get_min_max_avg(nums)
print(f"Numbers: {nums}")
print(f"Min: {minimum}, Max: {maximum}, Avg: {average}")


# ==============================================================================
# TUPLE vs LIST
# ==============================================================================

print("\n" + "="*70)
print("TUPLE vs LIST")
print("="*70)

comparison = """
┌──────────────┬─────────────┬─────────────┐
│ FEATURE      │ TUPLE       │ LIST        │
├──────────────┼─────────────┼─────────────┤
│ Syntax       │ ( )         │ [ ]         │
│ Mutable      │ NO          │ YES         │
│ Speed        │ Faster      │ Slower      │
│ Use case     │ Fixed data  │ Dynamic data│
│ Dict key     │ YES         │ NO          │
└──────────────┴─────────────┴─────────────┘
"""
print(comparison)

# Immutability demonstration
my_list = [1, 2, 3]
my_tuple = (1, 2, 3)

my_list[0] = 99  # This works
print(f"List modified: {my_list}")

# my_tuple[0] = 99  # This would cause an ERROR!
print("Tuples cannot be modified!")


# ==============================================================================
# SETS - UNORDERED UNIQUE COLLECTIONS
# ==============================================================================

print("\n" + "="*70)
print("SETS (Unordered collections of unique values)")
print("="*70)

# Creating sets
empty_set = set()  # Note: {} creates an empty dict, not set!
numbers = {1, 2, 3, 4, 5}
mixed = {1, "hello", 3.14, True}
from_list = set([1, 2, 2, 3, 3, 4])  # Duplicates removed!

print(f"Empty set: {empty_set}")
print(f"Numbers: {numbers}")
print(f"Mixed types: {mixed}")
print(f"From list [1,2,2,3,3,4]: {from_list}")

# Sets remove duplicates automatically
fruits = {"apple", "banana", "apple", "orange", "banana"}
print(f"\nSet with duplicates: {fruits}")


# ==============================================================================
# SET OPERATIONS
# ==============================================================================

print("\n" + "="*70)
print("SET OPERATIONS")
print("="*70)

fruits = {"apple", "banana", "orange"}
print(f"Original set: {fruits}")

# Add element
fruits.add("grape")
print(f"After add('grape'): {fruits}")

# Add multiple elements
fruits.update(["mango", "pear"])
print(f"After update(['mango', 'pear']): {fruits}")

# Remove element (raises error if not found)
fruits.remove("banana")
print(f"After remove('banana'): {fruits}")

# Discard element (no error if not found)
fruits.discard("kiwi")  # Won't cause error
print(f"After discard('kiwi'): {fruits}")

# Pop random element
removed = fruits.pop()
print(f"After pop(): {fruits}, removed: '{removed}'")

# Clear all elements
temp_set = {1, 2, 3}
temp_set.clear()
print(f"\nAfter clear(): {temp_set}")


# ==============================================================================
# SET METHODS
# ==============================================================================

print("\n" + "="*70)
print("SET METHODS")
print("="*70)

numbers = {1, 2, 3, 4, 5}
print(f"Set: {numbers}\n")

# Check membership
print(f"3 in numbers: {3 in numbers}")
print(f"10 in numbers: {10 in numbers}")

# Length
print(f"len(numbers): {len(numbers)}")

# Loop through set (unordered!)
print("\nLoop through set:")
for num in numbers:
    print(f"  {num}")


# ==============================================================================
# MATHEMATICAL SET OPERATIONS
# ==============================================================================

print("\n" + "="*70)
print("MATHEMATICAL SET OPERATIONS")
print("="*70)

set1 = {1, 2, 3, 4, 5}
set2 = {4, 5, 6, 7, 8}

print(f"Set 1: {set1}")
print(f"Set 2: {set2}\n")

# Union (all elements from both sets)
union = set1 | set2
print(f"Union (|): {union}")
print(f"Union method: {set1.union(set2)}")

# Intersection (common elements)
intersection = set1 & set2
print(f"\nIntersection (&): {intersection}")
print(f"Intersection method: {set1.intersection(set2)}")

# Difference (in set1 but not in set2)
difference = set1 - set2
print(f"\nDifference (-): {difference}")
print(f"Difference method: {set1.difference(set2)}")

# Symmetric difference (in either set, but not both)
sym_diff = set1 ^ set2
print(f"\nSymmetric Difference (^): {sym_diff}")
print(f"Symmetric difference method: {set1.symmetric_difference(set2)}")

# Subset and Superset
set_a = {1, 2, 3}
set_b = {1, 2, 3, 4, 5}

print(f"\nSet A: {set_a}")
print(f"Set B: {set_b}")
print(f"A is subset of B: {set_a.issubset(set_b)}")
print(f"B is superset of A: {set_b.issuperset(set_a)}")

# Disjoint (no common elements)
set_x = {1, 2, 3}
set_y = {4, 5, 6}
print(f"\nSet X: {set_x}")
print(f"Set Y: {set_y}")
print(f"X and Y are disjoint: {set_x.isdisjoint(set_y)}")


# ==============================================================================
# FROZEN SETS (Immutable Sets)
# ==============================================================================

print("\n" + "="*70)
print("FROZEN SETS (Immutable sets)")
print("="*70)

# Regular set
regular = {1, 2, 3}
regular.add(4)  # This works
print(f"Regular set: {regular}")

# Frozen set
frozen = frozenset([1, 2, 3])
# frozen.add(4)  # This would cause an ERROR!
print(f"Frozen set: {frozen}")

# Can be used as dictionary key
dict_with_set_key = {frozen: "This works!"}
print(f"Dict with frozenset key: {dict_with_set_key}")


# ==============================================================================
# SET COMPREHENSIONS
# ==============================================================================

print("\n" + "="*70)
print("SET COMPREHENSIONS")
print("="*70)

# Create set with comprehension
squares = {x**2 for x in range(1, 6)}
print(f"Squares: {squares}")

# With condition
evens = {x for x in range(1, 11) if x % 2 == 0}
print(f"Even numbers: {evens}")


# ==============================================================================
# PRACTICAL USES
# ==============================================================================

print("\n" + "="*70)
print("PRACTICAL USES")
print("="*70)

# Use 1: Remove duplicates
print("Use 1: Remove duplicates from list")
numbers_with_dupes = [1, 2, 2, 3, 3, 4, 5, 5]
unique_numbers = list(set(numbers_with_dupes))
unique_numbers.sort()
print(f"  Original: {numbers_with_dupes}")
print(f"  Unique: {unique_numbers}")

# Use 2: Find common elements
print("\nUse 2: Find common interests")
alice_likes = {"python", "java", "music", "sports"}
bob_likes = {"python", "javascript", "music", "art"}
common = alice_likes & bob_likes
print(f"  Alice: {alice_likes}")
print(f"  Bob: {bob_likes}")
print(f"  Common: {common}")

# Use 3: Find unique elements
print("\nUse 3: Find unique to each person")
only_alice = alice_likes - bob_likes
only_bob = bob_likes - alice_likes
print(f"  Only Alice: {only_alice}")
print(f"  Only Bob: {only_bob}")

# Use 4: Membership testing (very fast!)
print("\nUse 4: Fast membership testing")
valid_users = {"alice", "bob", "charlie", "david"}
user = "bob"
if user in valid_users:
    print(f"  Welcome, {user}!")


# ==============================================================================
# PRACTICE EXERCISES
# ==============================================================================

print("\n" + "="*70)
print("PRACTICE EXERCISES")
print("="*70)

# Exercise 1: RGB color as tuple
print("\nExercise 1: RGB Color")
red = (255, 0, 0)
green = (0, 255, 0)
r, g, b = red
print(f"  Red: RGB{red}")
print(f"  Components: R={r}, G={g}, B={b}")

# Exercise 2: Remove duplicates
print("\nExercise 2: Remove Duplicates")
words = ["apple", "banana", "apple", "orange", "banana", "grape"]
unique_words = list(set(words))
unique_words.sort()
print(f"  Original: {words}")
print(f"  Unique: {unique_words}")

# Exercise 3: Find common elements
print("\nExercise 3: Common Elements")
list1 = [1, 2, 3, 4, 5]
list2 = [4, 5, 6, 7, 8]
common = list(set(list1) & set(list2))
print(f"  List 1: {list1}")
print(f"  List 2: {list2}")
print(f"  Common: {common}")

# Exercise 4: Count unique words
print("\nExercise 4: Count Unique Words")
sentence = "the quick brown fox jumps over the lazy dog the fox"
words = sentence.split()
unique_count = len(set(words))
print(f"  Sentence: '{sentence}'")
print(f"  Total words: {len(words)}")
print(f"  Unique words: {unique_count}")

# Exercise 5: Student attendance
print("\nExercise 5: Student Attendance")
week1 = {"Alice", "Bob", "Charlie", "David"}
week2 = {"Bob", "Charlie", "Eve", "Frank"}
attended_both = week1 & week2
attended_either = week1 | week2
only_week1 = week1 - week2
print(f"  Week 1: {week1}")
print(f"  Week 2: {week2}")
print(f"  Attended both: {attended_both}")
print(f"  Attended either: {attended_either}")
print(f"  Only week 1: {only_week1}")


# ==============================================================================
# TRY IT YOURSELF
# ==============================================================================

print("\n" + "="*70)
print("TRY IT YOURSELF")
print("="*70)

exercises = """
1. Create a tuple for a date (year, month, day) and unpack it
2. Use a set to find unique letters in a word
3. Find students who passed both exams using set intersection
4. Create a function that returns coordinates as a tuple
5. Use sets to find duplicate values in a list

Try modifying this file and running it again!
"""
print(exercises)

# Your code here:
# TODO: Try the exercises above!
