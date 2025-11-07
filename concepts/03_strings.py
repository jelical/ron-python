"""
CONCEPT 3: STRINGS
==================

Strings are sequences of characters (text).
They're one of the most commonly used data types.
"""

print("="*70)
print("STRINGS IN PYTHON")
print("="*70)

# ==============================================================================
# CREATING STRINGS
# ==============================================================================

print("\n" + "="*70)
print("CREATING STRINGS")
print("="*70)

# Single or double quotes
message1 = 'Hello'
message2 = "World"
print(f"Single quotes: {message1}")
print(f"Double quotes: {message2}")

# Multi-line strings (triple quotes)
story = """This is a story
that spans multiple
lines of text."""
print(f"\nMulti-line string:\n{story}")

# Quotes inside strings
quote1 = "He said, 'Hello!'"  # Single quotes inside double quotes
quote2 = 'She said, "Hi!"'    # Double quotes inside single quotes
quote3 = "It's a nice day"    # Apostrophe in double quotes
print(f"\n{quote1}")
print(quote2)
print(quote3)


# ==============================================================================
# STRING OPERATIONS
# ==============================================================================

print("\n" + "="*70)
print("STRING OPERATIONS")
print("="*70)

# Concatenation (joining strings)
first = "Hello"
last = "World"
full = first + " " + last
print(f"Concatenation: '{first}' + ' ' + '{last}' = '{full}'")

# Repetition
word = "Ha"
laugh = word * 3
print(f"Repetition: '{word}' * 3 = '{laugh}'")

# Length
text = "Python"
print(f"Length of '{text}': {len(text)} characters")


# ==============================================================================
# STRING INDEXING AND SLICING
# ==============================================================================

print("\n" + "="*70)
print("STRING INDEXING (Access individual characters)")
print("="*70)

word = "PYTHON"
print(f"String: {word}")
print(f"\nIndex positions:")
print("  P   Y   T   H   O   N")
print("  0   1   2   3   4   5  (forward indexing)")
print(" -6  -5  -4  -3  -2  -1  (backward indexing)")

print(f"\nword[0] = '{word[0]}' (first character)")
print(f"word[2] = '{word[2]}'")
print(f"word[-1] = '{word[-1]}' (last character)")
print(f"word[-2] = '{word[-2]}'")

print("\n" + "="*70)
print("STRING SLICING (Get substrings)")
print("="*70)

text = "Hello World"
print(f"String: '{text}'")
print(f"\ntext[0:5] = '{text[0:5]}' (from index 0 to 4)")
print(f"text[6:11] = '{text[6:11]}' (from index 6 to 10)")
print(f"text[:5] = '{text[:5]}' (from start to index 4)")
print(f"text[6:] = '{text[6:]}' (from index 6 to end)")
print(f"text[:] = '{text[:]}' (entire string)")
print(f"text[::2] = '{text[::2]}' (every 2nd character)")
print(f"text[::-1] = '{text[::-1]}' (reverse string)")


# ==============================================================================
# STRING METHODS
# ==============================================================================

print("\n" + "="*70)
print("STRING METHODS (Functions that work on strings)")
print("="*70)

text = "  Hello Python World  "
print(f"Original: '{text}'")

# Case conversion
print(f"\nlower(): '{text.lower()}'")
print(f"upper(): '{text.upper()}'")
print(f"title(): '{text.title()}'")
print(f"capitalize(): '{text.capitalize()}'")

# Whitespace removal
print(f"\nstrip(): '{text.strip()}' (remove leading/trailing spaces)")
print(f"lstrip(): '{text.lstrip()}' (remove leading spaces)")
print(f"rstrip(): '{text.rstrip()}' (remove trailing spaces)")

# Searching and checking
word = "Python"
print(f"\nString: '{word}'")
print(f"startswith('Py'): {word.startswith('Py')}")
print(f"endswith('on'): {word.endswith('on')}")
print(f"find('th'): {word.find('th')} (returns index or -1)")
print(f"count('o'): {word.count('o')} (count occurrences)")

# Checking content
print(f"\nisalpha(): {word.isalpha()} (only letters?)")
print(f"isdigit(): {'123'.isdigit()} (only digits?)")
print(f"isalnum(): {'abc123'.isalnum()} (letters or digits?)")
print(f"isspace(): {'   '.isspace()} (only whitespace?)")

# Replacing
sentence = "I like cats"
print(f"\nOriginal: '{sentence}'")
print(f"replace('cats', 'dogs'): '{sentence.replace('cats', 'dogs')}'")

# Splitting and joining
csv_data = "apple,banana,orange"
print(f"\nString: '{csv_data}'")
fruits = csv_data.split(',')
print(f"split(','): {fruits}")

words = ["Hello", "Python", "World"]
print(f"\nList: {words}")
joined = " ".join(words)
print(f"' '.join(words): '{joined}'")


# ==============================================================================
# STRING FORMATTING
# ==============================================================================

print("\n" + "="*70)
print("STRING FORMATTING (Building strings with variables)")
print("="*70)

name = "Ron"
age = 12
grade = 8.5

# Method 1: f-strings (recommended, Python 3.6+)
message = f"My name is {name}, I'm {age} years old, and my grade is {grade}"
print(f"f-string: {message}")

# Method 2: format() method
message = "My name is {}, I'm {} years old".format(name, age)
print(f"format(): {message}")

# Method 3: % operator (old style)
message = "My name is %s, I'm %d years old" % (name, age)
print(f"% operator: {message}")

# f-string expressions
x = 10
y = 20
print(f"\nf-string expressions:")
print(f"{x} + {y} = {x + y}")
print(f"Square of {x}: {x**2}")

# Formatting numbers
pi = 3.14159265
print(f"\nFormatting numbers:")
print(f"pi = {pi}")
print(f"pi with 2 decimals: {pi:.2f}")
print(f"pi with 4 decimals: {pi:.4f}")

price = 9.5
print(f"Price: ${price:6.2f}")  # Width 6, 2 decimals


# ==============================================================================
# ESCAPE CHARACTERS
# ==============================================================================

print("\n" + "="*70)
print("ESCAPE CHARACTERS (Special characters)")
print("="*70)

print("Newline: Line 1\\nLine 2")
print("Line 1\nLine 2")

print("\nTab: Word1\\tWord2")
print("Word1\tWord2")

print("\nBackslash: C:\\\\Users\\\\Ron")
print("Quote: He said, \\\"Hello\\\"")

# Raw strings (ignore escape characters)
path = r"C:\Users\Ron\Documents"
print(f"\nRaw string: {path}")


# ==============================================================================
# STRING COMPARISON
# ==============================================================================

print("\n" + "="*70)
print("STRING COMPARISON")
print("="*70)

word1 = "apple"
word2 = "banana"
word3 = "Apple"

print(f"'{word1}' == '{word2}': {word1 == word2}")
print(f"'{word1}' < '{word2}': {word1 < word2} (alphabetical order)")
print(f"'{word1}' == '{word3}': {word1 == word3} (case-sensitive)")
print(f"'{word1}'.lower() == '{word3}'.lower(): {word1.lower() == word3.lower()}")


# ==============================================================================
# PRACTICE EXERCISES
# ==============================================================================

print("\n" + "="*70)
print("PRACTICE EXERCISES")
print("="*70)

# Exercise 1: Name formatter
print("\nExercise 1: Name Formatter")
first_name = "john"
last_name = "SMITH"
full_name = first_name.capitalize() + " " + last_name.capitalize()
print(f"Formatted name: {full_name}")

# Exercise 2: Email validator
print("\nExercise 2: Check Email")
email = "student@school.com"
has_at = "@" in email
has_dot = "." in email
is_valid = has_at and has_dot
print(f"Email: {email}")
print(f"Has @: {has_at}")
print(f"Has .: {has_dot}")
print(f"Valid format: {is_valid}")

# Exercise 3: Word counter
print("\nExercise 3: Word Counter")
sentence = "Python is a great programming language"
words = sentence.split()
word_count = len(words)
print(f"Sentence: {sentence}")
print(f"Number of words: {word_count}")

# Exercise 4: Password generator
print("\nExercise 4: Simple Password")
username = "Ron"
number = 123
password = username.lower() + str(number) + "!"
print(f"Generated password: {password}")

# Exercise 5: Palindrome checker
print("\nExercise 5: Palindrome Checker")
word = "radar"
reversed_word = word[::-1]
is_palindrome = word == reversed_word
print(f"Word: {word}")
print(f"Reversed: {reversed_word}")
print(f"Is palindrome: {is_palindrome}")


# ==============================================================================
# TRY IT YOURSELF
# ==============================================================================

print("\n" + "="*70)
print("TRY IT YOURSELF")
print("="*70)

exercises = """
1. Create a string with your full name and print each word on a new line
2. Take a sentence and count how many times the letter 'a' appears
3. Create a username from first name + last name (all lowercase, no spaces)
4. Reverse a string without using [::-1]
5. Check if a word starts with a vowel (a, e, i, o, u)

Try modifying this file and running it again!
"""
print(exercises)

# Your code here:
# TODO: Try the exercises above!
