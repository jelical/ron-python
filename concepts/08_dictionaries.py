"""
CONCEPT 8: DICTIONARIES
========================

Dictionaries store data as key-value pairs.
They're perfect for storing related information together.
"""

print("="*70)
print("DICTIONARIES IN PYTHON")
print("="*70)

# ==============================================================================
# CREATING DICTIONARIES
# ==============================================================================

print("\n" + "="*70)
print("CREATING DICTIONARIES")
print("="*70)

# Empty dictionary
empty = {}
print(f"Empty dictionary: {empty}")

# Dictionary with data
student = {
    "name": "Ron",
    "age": 12,
    "grade": 7,
    "school": "Python Academy"
}
print(f"\nStudent: {student}")

# Using dict() constructor
person = dict(name="Alice", age=25, city="New York")
print(f"\nPerson: {person}")

# Dictionary with different value types
mixed = {
    "name": "Bob",
    "scores": [85, 90, 78],
    "is_active": True,
    "details": {"height": 170, "weight": 65}
}
print(f"\nMixed types: {mixed}")


# ==============================================================================
# ACCESSING VALUES
# ==============================================================================

print("\n" + "="*70)
print("ACCESSING VALUES")
print("="*70)

student = {
    "name": "Ron",
    "age": 12,
    "grade": 7
}

print(f"Dictionary: {student}\n")

# Access using key
print(f"student['name'] = {student['name']}")
print(f"student['age'] = {student['age']}")

# Access using get() method (safer)
print(f"\nstudent.get('grade') = {student.get('grade')}")
print(f"student.get('city') = {student.get('city')}")  # Returns None
print(f"student.get('city', 'Unknown') = {student.get('city', 'Unknown')}")  # Default value


# ==============================================================================
# MODIFYING DICTIONARIES
# ==============================================================================

print("\n" + "="*70)
print("MODIFYING DICTIONARIES")
print("="*70)

student = {"name": "Ron", "age": 12}
print(f"Original: {student}")

# Add new key-value pair
student["grade"] = 7
print(f"After adding grade: {student}")

# Modify existing value
student["age"] = 13
print(f"After updating age: {student}")

# Remove key-value pair
del student["grade"]
print(f"After deleting grade: {student}")

# Remove and return value
student = {"name": "Ron", "age": 12, "grade": 7}
removed = student.pop("grade")
print(f"\nAfter pop('grade'): {student}")
print(f"Removed value: {removed}")

# Remove last item (Python 3.7+)
last_key, last_value = student.popitem()
print(f"After popitem(): {student}")
print(f"Removed: {last_key} = {last_value}")

# Clear all items
student = {"name": "Ron", "age": 12}
student.clear()
print(f"\nAfter clear(): {student}")


# ==============================================================================
# DICTIONARY METHODS
# ==============================================================================

print("\n" + "="*70)
print("DICTIONARY METHODS")
print("="*70)

student = {
    "name": "Ron",
    "age": 12,
    "grade": 7,
    "school": "Python Academy"
}

print(f"Dictionary: {student}\n")

# Get all keys
print(f"keys(): {list(student.keys())}")

# Get all values
print(f"values(): {list(student.values())}")

# Get all key-value pairs
print(f"items(): {list(student.items())}")

# Check if key exists
print(f"\n'name' in student: {'name' in student}")
print(f"'city' in student: {'city' in student}")

# Get length
print(f"\nlen(student): {len(student)}")

# Update multiple items
student.update({"age": 13, "city": "Boston"})
print(f"\nAfter update(): {student}")

# Copy dictionary
student_copy = student.copy()
print(f"\nCopy: {student_copy}")


# ==============================================================================
# LOOPING THROUGH DICTIONARIES
# ==============================================================================

print("\n" + "="*70)
print("LOOPING THROUGH DICTIONARIES")
print("="*70)

student = {
    "name": "Ron",
    "age": 12,
    "grade": 7
}

# Loop through keys
print("Loop through keys:")
for key in student:
    print(f"  {key}")

# Loop through keys (explicit)
print("\nLoop through keys (explicit):")
for key in student.keys():
    print(f"  {key}")

# Loop through values
print("\nLoop through values:")
for value in student.values():
    print(f"  {value}")

# Loop through key-value pairs
print("\nLoop through items:")
for key, value in student.items():
    print(f"  {key}: {value}")


# ==============================================================================
# NESTED DICTIONARIES
# ==============================================================================

print("\n" + "="*70)
print("NESTED DICTIONARIES")
print("="*70)

# Dictionary of dictionaries
students = {
    "student1": {
        "name": "Alice",
        "age": 12,
        "grade": 8.5
    },
    "student2": {
        "name": "Bob",
        "age": 13,
        "grade": 9.0
    },
    "student3": {
        "name": "Charlie",
        "age": 12,
        "grade": 7.5
    }
}

print("All students:")
for student_id, info in students.items():
    print(f"\n{student_id}:")
    for key, value in info.items():
        print(f"  {key}: {value}")

# Access nested values
print(f"\nstudent1's name: {students['student1']['name']}")
print(f"student2's grade: {students['student2']['grade']}")


# ==============================================================================
# DICTIONARY COMPREHENSIONS
# ==============================================================================

print("\n" + "="*70)
print("DICTIONARY COMPREHENSIONS")
print("="*70)

# Create dictionary from range
squares = {x: x**2 for x in range(1, 6)}
print(f"Squares: {squares}")

# Create dictionary from lists
names = ["Alice", "Bob", "Charlie"]
ages = [25, 30, 35]
people = {name: age for name, age in zip(names, ages)}
print(f"\nPeople: {people}")

# With condition
evens = {x: x**2 for x in range(1, 11) if x % 2 == 0}
print(f"\nEven squares: {evens}")


# ==============================================================================
# COMMON DICTIONARY PATTERNS
# ==============================================================================

print("\n" + "="*70)
print("COMMON DICTIONARY PATTERNS")
print("="*70)

# Pattern 1: Counting occurrences
print("Pattern 1: Count letter occurrences")
text = "hello world"
letter_count = {}
for letter in text:
    if letter != " ":
        letter_count[letter] = letter_count.get(letter, 0) + 1
print(f"  Text: '{text}'")
print(f"  Counts: {letter_count}")

# Pattern 2: Grouping data
print("\nPattern 2: Group by category")
items = [
    {"name": "apple", "type": "fruit"},
    {"name": "carrot", "type": "vegetable"},
    {"name": "banana", "type": "fruit"},
    {"name": "broccoli", "type": "vegetable"}
]

grouped = {}
for item in items:
    item_type = item["type"]
    if item_type not in grouped:
        grouped[item_type] = []
    grouped[item_type].append(item["name"])

for category, items in grouped.items():
    print(f"  {category}: {items}")

# Pattern 3: Default dictionary
print("\nPattern 3: Score tracker")
scores = {}
scores.setdefault("math", []).append(85)
scores.setdefault("math", []).append(90)
scores.setdefault("english", []).append(88)
print(f"  Scores: {scores}")

# Pattern 4: Merge dictionaries
print("\nPattern 4: Merge dictionaries")
dict1 = {"a": 1, "b": 2}
dict2 = {"c": 3, "d": 4}
merged = {**dict1, **dict2}  # Python 3.5+
print(f"  dict1: {dict1}")
print(f"  dict2: {dict2}")
print(f"  merged: {merged}")


# ==============================================================================
# SORTING DICTIONARIES
# ==============================================================================

print("\n" + "="*70)
print("SORTING DICTIONARIES")
print("="*70)

scores = {"Alice": 85, "Charlie": 92, "Bob": 78}
print(f"Original: {scores}")

# Sort by key
sorted_by_key = dict(sorted(scores.items()))
print(f"Sorted by key: {sorted_by_key}")

# Sort by value
sorted_by_value = dict(sorted(scores.items(), key=lambda x: x[1]))
print(f"Sorted by value: {sorted_by_value}")

# Sort by value (descending)
sorted_desc = dict(sorted(scores.items(), key=lambda x: x[1], reverse=True))
print(f"Sorted by value (desc): {sorted_desc}")


# ==============================================================================
# PRACTICE EXERCISES
# ==============================================================================

print("\n" + "="*70)
print("PRACTICE EXERCISES")
print("="*70)

# Exercise 1: Contact book
print("\nExercise 1: Contact Book")
contacts = {
    "Alice": "555-1234",
    "Bob": "555-5678",
    "Charlie": "555-9012"
}
print("Contacts:")
for name, phone in contacts.items():
    print(f"  {name}: {phone}")

# Exercise 2: Word frequency
print("\nExercise 2: Word Frequency")
sentence = "python is great and python is fun"
words = sentence.split()
frequency = {}
for word in words:
    frequency[word] = frequency.get(word, 0) + 1
print(f"Sentence: '{sentence}'")
print("Frequency:")
for word, count in frequency.items():
    print(f"  {word}: {count}")

# Exercise 3: Grade book
print("\nExercise 3: Grade Book")
gradebook = {
    "Alice": [85, 90, 88],
    "Bob": [78, 82, 80],
    "Charlie": [92, 95, 90]
}
print("Averages:")
for student, scores in gradebook.items():
    average = sum(scores) / len(scores)
    print(f"  {student}: {average:.2f}")

# Exercise 4: Inventory system
print("\nExercise 4: Inventory System")
inventory = {
    "apple": {"quantity": 50, "price": 0.50},
    "banana": {"quantity": 30, "price": 0.30},
    "orange": {"quantity": 40, "price": 0.60}
}
print("Inventory:")
for item, details in inventory.items():
    total_value = details["quantity"] * details["price"]
    print(f"  {item}: {details['quantity']} @ ${details['price']} = ${total_value:.2f}")

# Exercise 5: Student database
print("\nExercise 5: Student Database")
students = [
    {"name": "Alice", "age": 12, "grade": 8.5},
    {"name": "Bob", "age": 13, "grade": 9.0},
    {"name": "Charlie", "age": 12, "grade": 7.5}
]

# Find student with highest grade
best_student = max(students, key=lambda s: s["grade"])
print(f"Best student: {best_student['name']} with grade {best_student['grade']}")

# Average age
avg_age = sum(s["age"] for s in students) / len(students)
print(f"Average age: {avg_age:.1f}")


# ==============================================================================
# TRY IT YOURSELF
# ==============================================================================

print("\n" + "="*70)
print("TRY IT YOURSELF")
print("="*70)

exercises = """
1. Create a dictionary of countries and their capitals
2. Build a simple shopping cart with items and quantities
3. Create a phonebook where you can add, search, and delete contacts
4. Count how many times each word appears in a sentence
5. Create a dictionary of students with their subjects and grades

Try modifying this file and running it again!
"""
print(exercises)

# Your code here:
# TODO: Try the exercises above!
