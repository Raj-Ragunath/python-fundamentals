"""
Introduction to Strings in Python

Strings in Python are sequences of characters and are among the most widely used data types.

Strings are immutable, which means that once a string is created, its characters cannot be modified directly.
This property of strings ensures that strings can be passed around safely in a program without altering the original data.
Python treats single characters as strings of length one, making it consistent in handling textual data.
Various operations such as sliving, concatenating, and formatting are available, allowing for robust manipulation of text data.
"""

"""
Creating a String
Strings in Python can be created using single quotes, double quotes, or triple quotes for multiline strings. 
This flexibility built into Python allowing for different quote types able to be used to create strings allows for easy handling of text data in various scenarios:

- Single quotes: Single quotes are ideal for most strings, and helps in avoiding issues with special characters like double quote. 
- Double quotes: Useful when the string itself contains single quotes / apostrophes.
- Triple quotes: Best for creating multiline strings and strings that contain both single and double quotes.
"""

# Example - Using Different Quote Types to Define Strings:
# Defining a string with single quotes. 
single_quote_string = 'Hello, World!'
print(single_quote_string)
print()

# Definding a string with double quotes to include an aposteophe.
double_quote_string = "It's cold outside"
print(double_quote_string)
print()

# Defining a multiline string with triple quotes
multiline_string = """This string spans 
multiple lines,
incuding the "quotes" and 'apostophes'."""
print(multiline_string) # Output will show a string over multiple lines.

"""
Explanation
- single_quote_string is encapsulated within single quotes, suitable for simple string.
- doube_quote_string uses double quotes to incorporate an apostrophe, demonstrating the utility of double quotes in such cases.
- multiline_string uses triple quotes to span multiple lines and include both single and double quotes, showing how triple quotes can be useful for complex strings.

"""

"""
Accessing String Characters and Understanding String Indexing

String indexing in Python is a powerful feature that allows you to access individual characters in a string. Python supports both positive and negative indexing.

- Positive indexing: Begins at the start of the string with the index 0 for the first character. 1 for the second character, and so on.

- Negative Indexing: Start at the end of the string with the index -1 for the last character, -2 for the second-last character, and continues similarly towards the start of the string.

                     D  e  s  i  g  n 
Positinve Indexing   0  1  2  3  4  5
Negative Indexing   -6 -5 -4 -3 -2 -1
"""

# Example - Accessing String Characters and Understanding String Indexing
"""
Here, we demonstrate how to access characters from a given string using both positive and negative indexing, and we'll print the outputs to illustrate.
"""
# Defining a string to work with.
phrase = "Python programming is fun!"
print("Using positive indexing: ", phrase[7]) # Output: p.
print("Using negative indexing: ", phrase[-19]) # Output is also p. 

# Accessing the first character using postiive indexing.
first_char = phrase[0]
print("The first character of the phrase, using positive indexing is: ", first_char)

# Accessing the last character using negative indexing.
last_char = phrase[-1]
print("The last character of the phase, using negative indexing, is: ", phrase[-1])

"""
Explanation:
phrase[7] : Accessing the eight character using positive indexing, this is 'p' in "Python programming is fun!"
phrase[-18] : Accessing the 18th character fron the end using negative indexing, which is 'p' in the same string.
first_char = phrase[0] - Retreieves 'P', the first character, demonstrating positive indexing starting at zero.
last_char = phrase[-1] : Retrieves '!', the last character, showcasing negative indexing starting from the end.
"""

"""
Updating String in Python

In Python, string are immutable, which means that once a string is created, its characters cannot be changed individually. However, you can create new strings based on existing ones by combining slicing and concatenation techniques, effectively 'updating' a string by creating a modified version of it.
"""

# Example - Updating Strings in Python
"""
Here's how you can modify a string by creating a new one throuh concatenation and slicing:
"""

# Original string
original_string = "Hello, world!"

# Modifying the string to change 'world' to 'Python'
updated_string = original_string[:7] + 'Python!' # Slicing the original string and adding a new substring. 
print(updated_string) # Output: Hello, Python!

"""
original_string[:7] : This slices the original string from the beginning to the position before index 7, extracting "Hello, " from the original string.
Concatenating "Python!" : The string "Python!" is added to the end of the sliced string, resulting in a new string "Hello, Python!"
This method does not change the original string, but instead creates a new string with the desired modifications.
"""

"""
Concatenation Strings in Python
Concatenation is the process of joining two or more strings into a single one. In Python, this can be done using the + operator or the join() method for more complex operations.
"""

# Example - Concatenating Stirngs in Python
# Simple concatenation with the + operator
greeting = 'Hello'
name = 'Alice'
message = greeting + ', ' + name + '!'
print(message)

# Using join() to concatenate multiple strings in a list.
words = ["Python", "is", "awesome"]
sentence = " ".join(words) + '.'
print(sentence)

"""
Explanation
- greeting + ',' + name + '!'. Concatenates several strings and commas to form a greeting message.
" ".join(words): The join() method is used here to concatenate all elements in the list words, separated by spaces. This is useful for more complex concatenations where elements are in an iterable like a list.
"""

"""
String Formatting in Python
String formatting allows for creating more complex and dynamtically generated strings.
Python provides several methods for formatting strings, including the older % formatting, the str.format() method, and f-strings (formatted string literals) introduced in Python 3.6. 
"""

# Example - String Formatting in Python
print("String formatting in Python Example")
name = "Alice"
age = 38
formatted_string = f"{name} is {age} years old."
print(formatted_string)

"""
Explanation:
f"{name} is {age} years old": The f-string format allows you to embed expressions inside string literals directly. 
Variables name and age are inserted directly into the string, making the code very clean and readable.
"""

"""
Looping Through Strings

Looping through strings involves accessing each character in the string one at a time. This can be done using a for loop, which iterates over each character in the string. 
"""

# Example - Looping Through Strings
print("Example - Looping Through Strings")

for character in "Hello, world":
    print(character, end=" ")

"""
Explanation:
for character in "Hello, world!": This loop iterates over each character in the string. The character variable takes the value of each character sequentially from the string "Hello, world!".

print(character, end=" "): Prints each character followed by a space instead of the default newline. 
"""

"""
Python - Escape Characters

Escapre characters in Python are used to perform specific actions within strings that would otherwise be difficult or impossible to represent.
These characters are prefixed by a backslack ( \ ) and are essential when you need to include special characters in a string, like newlines, tabs, or quotes.

Understanding escapre characters is crucial for formatting output correctly, creating strings that include special characters, writing code that iteracts seamlessly with various data formats and systems.
"""

"""
Escape Characters
Here is a table of common escape characters in Python, each with a description and example:

Escape Character    Description     Example Usage
\\                  Backslash       "This is a backslash \\\\"
\'                  Single Quote    'It\'s a single quote"
\"                  Double Quote    "He said \"Hello\""
\n                  Newline         "First line\nSecond line"
\t                  Horizontal Tab  "Column 1\tColumn 2"
\r                  Carriage Return "Hello\rWorld"
\b                  Backspace       "ABC\b"
\f                  Form feed       "Page\fNew page"
\ooo                Character with  "\101" (A)
                    Octal Value ooo
\xhh                Character with
                    hex value hh    "\x41" (A)
"""

"""
This lesson covers essential techniques for working with string in Python, 
from modifying and combining strings to formatting and iterating over them. 
Each technique has unique applications and is critical for effective string 
manipulation in Python programming. 
"""
