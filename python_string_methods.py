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
print("Left Strip")
text_left_strip = "       Text String"
print("Text Without Left Strip:", text_left_strip)
print("Text With Left Strip:",text_left_strip.lstrip())
print()

print("Right Strip")
text_right_strip = "Text String:        "
print("Text Without Right Strip:", text_right_strip, "Text Length: ", len(text_right_strip))
print("Text With Right Strip:", text_right_strip.rstrip()) 
print("Text Length: ", len(text_right_strip.rstrip()))
print()

print("Strip, both left and right")
text_strip = "     text      "
print("Text without Strip:", text_strip, "Text length:", len(text_strip))
print("Text with Strip:", text_strip.strip()) 
print("Text Length:", len(text_strip.strip()))
print()

print("Split")
text = "Hello, Python! Welcome to programming."
print("Split text into words based on space delimiter:", text.split())  
print()

print("Right Split - Splitting Words off the Right of the String")
text = "Hello, Python! Welcome to programming."
print("Split off 1 word form the right:" , text.rsplit(' ', 1))
print("Split off 2 words form the right:" , text.rsplit(' ', 2))
print("Split off 3 words form the right:" , text.rsplit(' ', 3))
print("Split off 4 words form the right:" , text.rsplit(' ', 4))
print()

print("Splitting New Lines Into a List")
text = "This is line one.\nThis is line 2.\nThis is line 3.\nThis is line 4"
print("Text Before Splitlines: ", text)
print("After: ", text.splitlines())
print()

print("Partition")
text = "This life"
print("Original Text:", text)
print("Partitioned List of Original Text: ", text.partition(" "))
print()

print("Join")
text_to_join = ["Hello,", "I", "Love", "Learning", "Python!"]
print("Text to join using the .join() method:", text_to_join)
print("Joined text:", " ".join(text_to_join))
print()

print("Remove Prefix")
name_with_prefix = "Mr. Ragunath"
print("Name with Prefix:", name_with_prefix)
print("Name with Prefix Removed:", name_with_prefix.removeprefix("Mr. "))
print()

print("Remove Suffix")
title_with_suffix = "Tesla Model Y"
print("Car Model with Suffix:", title_with_suffix)
print("Car Model without Suffix:", title_with_suffix.removesuffix("Model Y"))
print()
"""
Explanation
Refer to table above.
"""

"""
Python - Boolean String Methods
Boolean string methods in Python provide a way to check for specific properties of strings.
These methods are useful for validating the contents of strings before processing them in your application, such as ensuring that a string contains only certain types of characters (digits, alphanumeric, etc.) or conforms to a specific format.
These methods return True or False depending on whether the string meets the conditions specified by the method.

Here is a detailed table of the Boolean string methods available in Python, each with a description:

Method          Description
isalnum()       Returns True if all characters in the string are alphanumeric (letters and numbers only)
isalpha()       Returns True if all characters in the string are alphabetic.
isdigit()       Returns True if all characters in the string are digits.
isdecimal()     Returns True if all characters in the string are decimal characters.
isnumeric()     Returns True if all characters in the string are numeric characters.
islower()       Returns True if all cased characters in the string are lowercase and there is at least one cased character.
isupper()       Returns True if all cased characters in the string are uppercase and there is at least one cased character.
istitle()       Returns True if the string is a titlecased string and there is at least one character, i.e., uppercase characters may only follow uncased characters and lowercase characters only cased ones.
isspace()       Returns True if there are only whitespace characters in the string and there is at least one character.
isidentifier()  Returns True if the string is a valid identifier accroding to Python's language definitions.
isprintable()   Returns True if all characters in the string are printiable or the string is empty.
endswith(suffix)    Returns True is the string end with the specified suffix, otherwise False.
startswith(prefix)  Returns True if the string starts with the specified prefix, otherwise False.
"""

# Examples Using Python Boolean String Methods:
# text = "Hello123"
print("Is alphanumeric?", text.isalnum())  # Output: True
print("Is alphabetic?", text.isalpha())  # Output: False

numeric_text = "123456"
print("Is numeric?", numeric_text.isdigit())  # Output: True

formatted_text = "Python Programming"
print("Is titlecase?", formatted_text.istitle())  # Output: True
print("Starts with 'Python'?", formatted_text.startswith("Python"))  # Output: True
print("Ends with 'Programming'?", formatted_text.endswith("Programming"))  # Output: True 

"""
Explanation:

"""

"""
Python - Find and Replace Methods

The find and replace methods in Python are essential for text processing, allowing you to search for substrings within a string and modify content based on specific criteria.
These methods can help locate positions, count occurences, check for substring presence, and replace portions of the string conditionally.

Here's a detailed table summarizing the find and replace methods in Python, along with their descriptions:

Method                  Description
count(sub, beg, end)    Counts how many times a substring sub occurs in the string or in a specified substring.
find(sub, beg, end)     Searches for the substring sub within the string or a specified substring and returns the index of the first occurance, or -1 if not found.
index(sub, beg, end)    Similar to find(), but raises a ValueError if the substring sub is not found.
replace(old, new, max)  Replaces occurances of a substring old with new, replacing all occurances unless max is specified. 
rfind(sub, beg, end)    Searches from the substring sub from the end of the string or a specified substring, and returns the index of the last occurances of -1 if not found. 
rindex(sub, beg, end)   Similar to rfind(), but raises a ValueError if the substring sub is not found.
startswith(sub, beg, end)   Checks if the string or a specified substring starts with the substring sub and returns True or False.
endswith(suffix, beg, end)  Checks if the string or a specified substring ends with the suffix suffix and returns True or False.
"""

text = "hello world, hello universe, hello multiverse"
print("Occurances of 'hello':",text.count('hello'))
print("Index of the work 'universe':", text.find('universe'))
print("Index of the work 'universe':", text.index('universe'))
print("Replace 'hello' with 'goodbye':", text.replace('hello', 'goodbye'))
print("Find index of the word 'hello' searching from the right: ", text.rfind('hello'))
print("Find index of the word 'hello' searching from the right: ", text.rindex('hello'))
print("Check if the string starts with 'hello':", text.startswith('hello'))
print("Check if the string ends with 'multiverse': ", text.endswith('multiverse'))

"""
Explanation:

"""

"""
The string methods discussed in this lesson ar fundemental to effective text manipulation in Python, enabling you to format, search, and alter strings efficiently.
These tools are indispensable for data processing, ensuring data integrity and simplifying interactions with text across various applications.
By leveraging these methods, Python programmers can enhance the flexibility and robustness of their code, making it well-suited for a wife range of programming tasks involving textual data.
"""