"""
CONCEPT 10: FILE HANDLING
==========================

Learn how to read from and write to files.
Files let you save data permanently.
"""

print("="*70)
print("FILE HANDLING IN PYTHON")
print("="*70)

# ==============================================================================
# WRITING TO FILES
# ==============================================================================

print("\n" + "="*70)
print("WRITING TO FILES")
print("="*70)

# Write mode ('w') - creates new file or overwrites existing
with open("test_file.txt", "w") as file:
    file.write("Hello, World!\n")
    file.write("This is a test file.\n")
    file.write("Python is awesome!\n")

print("✓ Created test_file.txt with 'w' mode (write)")

# Append mode ('a') - adds to end of file
with open("test_file.txt", "a") as file:
    file.write("This line was appended.\n")
    file.write("Another appended line.\n")

print("✓ Appended to test_file.txt with 'a' mode (append)")


# ==============================================================================
# READING FROM FILES
# ==============================================================================

print("\n" + "="*70)
print("READING FROM FILES")
print("="*70)

# Read entire file
print("\nMethod 1: read() - entire file as one string")
with open("test_file.txt", "r") as file:
    content = file.read()
    print(content)

# Read line by line
print("Method 2: readline() - one line at a time")
with open("test_file.txt", "r") as file:
    line1 = file.readline()
    line2 = file.readline()
    print(f"Line 1: {line1.strip()}")
    print(f"Line 2: {line2.strip()}")

# Read all lines into a list
print("\nMethod 3: readlines() - list of lines")
with open("test_file.txt", "r") as file:
    lines = file.readlines()
    print(f"Total lines: {len(lines)}")
    for i, line in enumerate(lines, 1):
        print(f"  {i}: {line.strip()}")

# Best practice: loop through file object
print("\nMethod 4: Loop through file (best for large files)")
with open("test_file.txt", "r") as file:
    for i, line in enumerate(file, 1):
        print(f"  {i}: {line.strip()}")


# ==============================================================================
# FILE MODES
# ==============================================================================

print("\n" + "="*70)
print("FILE MODES")
print("="*70)

modes = """
MODE  │ DESCRIPTION
──────┼────────────────────────────────────────
'r'   │ Read (default) - error if file doesn't exist
'w'   │ Write - creates new or overwrites existing
'a'   │ Append - adds to end, creates if needed
'x'   │ Exclusive create - error if file exists
'r+'  │ Read and write
'w+'  │ Write and read (overwrites)
'a+'  │ Append and read

Add 'b' for binary mode: 'rb', 'wb', 'ab'
"""
print(modes)


# ==============================================================================
# THE with STATEMENT
# ==============================================================================

print("\n" + "="*70)
print("THE 'with' STATEMENT (Context Manager)")
print("="*70)

explanation = """
WHY USE 'with'?
- Automatically closes the file
- Even if an error occurs
- Cleaner and safer code

❌ OLD WAY:
file = open("file.txt", "r")
content = file.read()
file.close()  # Must remember to close!

✅ BETTER WAY:
with open("file.txt", "r") as file:
    content = file.read()
# File automatically closed here!
"""
print(explanation)


# ==============================================================================
# FILE PATHS
# ==============================================================================

print("\n" + "="*70)
print("FILE PATHS")
print("="*70)

import os

print(f"Current directory: {os.getcwd()}")

# Create a file in current directory
with open("example.txt", "w") as file:
    file.write("File in current directory\n")
print("✓ Created example.txt in current directory")

# Relative path (from current directory)
# with open("subfolder/file.txt", "w") as file:  # Need to create subfolder first
#     file.write("File in subfolder\n")

# Absolute path
# with open("/home/user/myfile.txt", "w") as file:
#     file.write("File with absolute path\n")

path_info = """
PATH TYPES:
- Relative: "file.txt", "folder/file.txt"
- Absolute: "/home/user/file.txt" (Linux/Mac)
- Absolute: "C:\\Users\\user\\file.txt" (Windows)

Use os.path.join() for cross-platform paths
"""
print(path_info)


# ==============================================================================
# FILE OPERATIONS
# ==============================================================================

print("\n" + "="*70)
print("FILE OPERATIONS")
print("="*70)

# Check if file exists
print(f"\nFile exists ('test_file.txt'): {os.path.exists('test_file.txt')}")

# Get file size
file_size = os.path.getsize('test_file.txt')
print(f"File size: {file_size} bytes")

# Rename file
os.rename('example.txt', 'renamed_example.txt')
print("✓ Renamed example.txt to renamed_example.txt")

# Delete file
if os.path.exists('renamed_example.txt'):
    os.remove('renamed_example.txt')
    print("✓ Deleted renamed_example.txt")


# ==============================================================================
# WORKING WITH CSV FILES
# ==============================================================================

print("\n" + "="*70)
print("WORKING WITH CSV FILES")
print("="*70)

import csv

# Write CSV file
print("\nWriting CSV file...")
students = [
    ["Name", "Age", "Grade"],
    ["Alice", 12, 8.5],
    ["Bob", 13, 9.0],
    ["Charlie", 12, 7.5]
]

with open("students.csv", "w", newline='') as file:
    writer = csv.writer(file)
    writer.writerows(students)
print("✓ Created students.csv")

# Read CSV file
print("\nReading CSV file:")
with open("students.csv", "r") as file:
    reader = csv.reader(file)
    for row in reader:
        print(f"  {row}")

# Read CSV with DictReader
print("\nReading CSV as dictionary:")
with open("students.csv", "r") as file:
    reader = csv.DictReader(file)
    for row in reader:
        print(f"  {row['Name']}: Grade {row['Grade']}")


# ==============================================================================
# WORKING WITH JSON FILES
# ==============================================================================

print("\n" + "="*70)
print("WORKING WITH JSON FILES")
print("="*70)

import json

# Write JSON file
print("\nWriting JSON file...")
data = {
    "students": [
        {"name": "Alice", "age": 12, "grades": [8.5, 9.0, 8.0]},
        {"name": "Bob", "age": 13, "grades": [7.5, 8.0, 7.0]},
        {"name": "Charlie", "age": 12, "grades": [9.0, 9.5, 8.5]}
    ],
    "class": "Python 101",
    "year": 2024
}

with open("data.json", "w") as file:
    json.dump(data, file, indent=2)
print("✓ Created data.json")

# Read JSON file
print("\nReading JSON file:")
with open("data.json", "r") as file:
    loaded_data = json.load(file)
    print(f"  Class: {loaded_data['class']}")
    print(f"  Year: {loaded_data['year']}")
    print(f"  Students:")
    for student in loaded_data['students']:
        avg = sum(student['grades']) / len(student['grades'])
        print(f"    {student['name']}: avg grade {avg:.2f}")


# ==============================================================================
# EXCEPTION HANDLING WITH FILES
# ==============================================================================

print("\n" + "="*70)
print("EXCEPTION HANDLING WITH FILES")
print("="*70)

# Try to read non-existent file
print("\nTrying to read non-existent file:")
try:
    with open("nonexistent.txt", "r") as file:
        content = file.read()
except FileNotFoundError:
    print("  Error: File not found!")

# Try to write to protected location
print("\nSafe file operations:")
try:
    with open("test_file.txt", "r") as file:
        content = file.read()
        print("  ✓ File read successfully")
except FileNotFoundError:
    print("  Error: File not found!")
except PermissionError:
    print("  Error: Permission denied!")
except Exception as e:
    print(f"  Error: {e}")


# ==============================================================================
# PRACTICE EXERCISES
# ==============================================================================

print("\n" + "="*70)
print("PRACTICE EXERCISES")
print("="*70)

# Exercise 1: Word counter
print("\nExercise 1: Count words in file")
with open("test_file.txt", "r") as file:
    content = file.read()
    words = content.split()
    print(f"  Total words: {len(words)}")

# Exercise 2: Line counter
print("\nExercise 2: Count lines in file")
with open("test_file.txt", "r") as file:
    lines = file.readlines()
    print(f"  Total lines: {len(lines)}")

# Exercise 3: Find and replace
print("\nExercise 3: Find and replace")
with open("test_file.txt", "r") as file:
    content = file.read()

new_content = content.replace("test", "example")

with open("modified_file.txt", "w") as file:
    file.write(new_content)
print("  ✓ Created modified_file.txt with replacements")

# Exercise 4: Copy file
print("\nExercise 4: Copy file")
with open("test_file.txt", "r") as source:
    with open("copy_file.txt", "w") as destination:
        destination.write(source.read())
print("  ✓ Copied test_file.txt to copy_file.txt")

# Exercise 5: Append timestamp
print("\nExercise 5: Append timestamp to file")
from datetime import datetime

with open("log_file.txt", "a") as file:
    timestamp = datetime.now().strftime("%Y-%m-%d %H:%M:%S")
    file.write(f"Log entry at {timestamp}\n")
print("  ✓ Appended timestamp to log_file.txt")


# ==============================================================================
# CLEANUP
# ==============================================================================

print("\n" + "="*70)
print("CLEANUP")
print("="*70)

# Remove created files
files_to_remove = [
    "test_file.txt",
    "students.csv",
    "data.json",
    "modified_file.txt",
    "copy_file.txt",
    "log_file.txt"
]

for filename in files_to_remove:
    if os.path.exists(filename):
        os.remove(filename)
        print(f"  ✓ Removed {filename}")


# ==============================================================================
# TRY IT YOURSELF
# ==============================================================================

print("\n" + "="*70)
print("TRY IT YOURSELF")
print("="*70)

exercises = """
1. Create a program that writes your favorite movies to a file
2. Read a file and count how many times a specific word appears
3. Create a simple diary program that appends entries with dates
4. Write a program that reads a CSV file and calculates averages
5. Create a contact book that saves contacts to a JSON file

Try modifying this file and running it again!
"""
print(exercises)

# Your code here:
# TODO: Try the exercises above!
