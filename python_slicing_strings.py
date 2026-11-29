"""
Python Slicing Strings

Slicing is a powerful feature in Python that allows you to extract a substring from a string.
This is done by specifying the start point and end point of the slice, making it a versatile tool for handling text data.

Slicing can be performed with positive or negative indicies, and you can define the slice to include every nth character.
Unstanding how to slice strings correctly can help in data parsing, manipulation, and cleaning processes, which are common in web development and data science.
"""

"""
Syntax of String Slicing

To slice a string in python, you use the slice notation, which includes brackets [] containing a start index, an end index, and an optional step:

substring = string[start:end:step]

Start Index : The beginning position where the slice starts (inclusive).
End Index : The position where the slice ends (exclusice). If omitted, slices through the end of the string.
Step: A value that allows skipping characters. For instance, a step of 2 skips every other character.
"""

"""
Examples of Demonstrating String Slicing. 

Let's explore slicing with various examples to cover positive and negative indexing, slicing from start to end, and using steps.
"""

"""
Example: Positive Indexing

Positive indexing starts counting from 0 at the beginning of the string.

"""

print("Example - Positive Indexing")
text = "Hello, Python!"
# Slice from index 7 to 12
print(text[7:14])

"""
Explanation:
text[7:13] : Extracts characters from index 7 up to, but not including, index 13. This slice includes the substring "Python".
"""

"""
Example: Negative Indexing
Negative indexing starts counting backward from -1 at the end of the string.
"""

print("Example - Negative Indexing")
text = "Hello, Python!"
print(text[-7:-1])

"""
Explanation: 
text[-7,-1] : Extracts characters starting from the seventh-last ('P') up to, but not including the last ('!'). 
This captures the substring "Python".
"""

"""
Example: Slicing from the Start to End
You can omit the start index to begin from the state, or admit the end index to go through to the end of the string. 
"""
text = "Hello, Python!"
# Slice from the beginning to index 6.
print(text[:6]) # Output: Hello,
# Slice from index 7 to the end.
print(text[7:]) # Output: Python!

"""
Explanation:
text[:6] : Extracts characters from the start of the string up to, but not including, index 6, resulting in "Hello,"
text[7:] : Starts the slice at index 7 and goes to the end of the string, capturing "Python!".
"""

"""
Example: Using Steps in Slicing
The step value in slicing lets you skip characters and extract parts of the string accordingly.
"""

text = "Hello, Python!"
# Slice every other character from the string.
print(text[::2])

"""
Explanation:
text[::2] : Slices the entire string but picks every second character, starting from the first. It selects 'H', skips "e", selects "l", and so on, resulting in "Hlo yhn". The comma and the exclamation mark sit at odd positions (5 and 13), so they are skipped.
"""

"""
These examples demonstrate how slicing can be used to efficiently manipulate and extract required parts of string in Python.
By mastering string slicing, you can handle text more effectively, whether you're developing applications, scripting, or doing data analysis.
"""

