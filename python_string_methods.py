"""
Python - String Methods

String methods in Python provide powerful tools for performing transformations and queries on string data. 
These methods can simplify tasks related to case conversion, alignment, splitting and joining, checking 
conditions (Boolean methods), finding and replacing substrings, and translating characters.

Understanding these methods is essential for efficient string manipulation and can significantly enhance text processing capabilities within Python applications.
"""

"""
Case Conversion Methods

Case conversion methods are used to change the text format between uppercase and lowercase. 
These methods do not modify the original string but return new strings with the changes applied. 

Method          Description                                                     Time Complexity
upper()         Converts all the lowercase letters in a string to uppercase.    O(n)
lower()         Converts all the uppercase letters in a string to lowercase.    O(n)
capitalize()    Capitalizes the first letter of the string and makes other      O(n)
                letters lowercase. 
title()         Converts the first letter of each word to uppercase and the     O(n)
                rest to lowercase. 

swapcase()      Swaps the case of each letter in the string.                    O(n)
"""
print("Examples - Case Conversion Methods")
text = "Python is fun!"
print("Uppercase: ", text.upper())
print("Lowercase: ", text.lower())
print("Capitalize: ", text.capitalize())
print("Title: ", text.title())
print("Swapcase: ", text.swapcase())

"""
Explanation:
text.upper() : Converts all the characters in text to uppercase.
text.lower(): Converts all the characters in text to lowercase.
text.capitalize() : No change, because the first letter of the string is already capitalized.
text.title() : Converts the first letter of each word in the string to uppercase.
text.swapcase() : Swaps uppercase letters to lower lowercase and lowercase letters to uppercase.
"""

"""
Alignment Methods
Alignment methods help in formatting text by aligning it within a specified width.

Method          Description
center(width)   Centers the string within a specified width.
ljust(widht)    Left-justifies the string in the specified width.
rjust(width)    Right-justifies the string in the specified width.
"""

# Example - Using center()
print()
print("Examples: Alignment Methods")
title = "Menu"
print("Center Text: ", title.center(20, '-'))
print("Left Justify Text: ", title.ljust(20, '-'))
print("Right Justify Text: ", title.rjust(20, '-'))

"""
Split and Join Methods
Splitting and joining methods in Python are crucial for manipulating strings based on specific delimiters or conditions. 
These methods allow you to break a string into substrings, remove spaces, or combine multiple strings efficiently.
Understanding these functions is essential for tasks such as data cleaning, parsing, and preparing text for further processing. 

Here is a detailed table of the split and join methods provided by Python, each with a concise description:

Method          Description
lstrip()        Removes all leading whitespaces from the string.
rstrip()        Removes all trailing whitespaces from the string.
strip()         Removes both leading and trailing whitespaces from the string.
rsplit()        Splits the string from the right at the specified separator and returns a list of substrings. 
split()         Splits the string according to the specified delimiter (defaults to any whitespace) and 
                returns a list of substrings. 
splitlines()    Splits the string at newline characters (\n) and returns a list of lines, without new lines.
partition()     Splits the string into a tuple of three elements around the first occurance of the specified 
                separator: the part before the separator, the separator itself, and the part after.
rpartition()    Splits the string into tuple of three elements around the last occurance of the specified 
                separator: the part before the separator, the separator itself, and the part after. 
join()          Joins the elements of an iterable into a single string, separated by the string on which join() is called. 
removeprefix()  Returns a string with specified prefix removed, if present.
removesuffix()  Returns a string with the specified suffix removed, if present. 

"""

print()
print("Examples: Split and Join Methods")
text_left_strip = "       Text String"
print("Text Without Left Strip:", text_left_strip)
print("Text With Left Strip:",text_left_strip.lstrip())
text_right_strip = "Text String:        "
print("Text Without Right Strip:", text_right_strip, "Text Length: ", len(text_right_strip))
print("Text With Right Strip:", text_right_strip.rstrip(), "Text Length: ", len(text_right_strip.rstrip()))

