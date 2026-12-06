"""
Python - Unpack Tuple Items
Tuple unpacking is a feature in Python that simplifies the assignment of elements from a tuple into separate variables.
This method is not only syntactically clean but also improves code readability and efficiency, it is especially useful in scenarios where fundtions return multiple values or when working with complex data structures. 
"""

"""
Why Tuple Unpacking is Important
Tuple unpacking enhances code readability by eliminating the need for indexing when extracting tuple elements.
This can make code less prone to errors and easier to understand at a glance.
It also aligns with Python's philosophy of emphasizing readability and simplicity. 
"""

# Example : Basic Tuple Unpacking
my_tuple = (1, 'Hello', 3.14)

# Unpack the tuple into variables
a, b, c = my_tuple
print('a:', a)
print('b:', b)
print('c:', c)

"""
Explanation:
The tuple my_tuple contains three elements.
These elements are unpacked into three variables a, b and c respectively. a receives 1, b recieves "Hello", and c recieves 3.14.
"""

"""
Common Errors in Tuple Unpacking
When unpacking, the numbre of variables where tuple elements are being assigned must match the number of elements in the tuple.
If they do not match, Python raises a ValueError, which can crash a program if not handled properly.

To safely unpack tuples, you can use Python's error handling mechanism, the try-except block.
This ensures that your program can gracefully handle mismatches between tuple size and the number of unpacking variables.
"""

# Example - Tuple Unpacking Error Handling
# Define a tuple with three elements
my_tuple = (1, "Hello", 3.14)

# Attempting to unpack into four variables
try:
    a, b, c, d = my_tuple
except ValueError as e:
    print('Error:', e)

"""
Explanation:
The try block attempts to unpack four variables from a tuple that only contains three elements.
The except ValueError as e block catches the error and prints an error message. This prevents the program from crashing and provides feedback on what went wrong.
"""

"""
Advanced Unpacking Techniques
Python supports extended tuple unpacking, which allows for a flexible number of variables by using the asterisk * symbol.
This feature is particularly useful when you want to capture multiple elements from the tuple into a list while assigning the remaining elements to standalone variables.
"""

# Example - Advanced Unpacking Techniques
my_extended_tuple = (1, 2, 3, 4, 5, 6)

# Using advanced unpacking
first, *middle, last = my_extended_tuple
print("First:", first)
print("Middle:", middle)
print("Last:", last)

"""
Explanation:
first, *middle, last = my_extended_tuple : first and last are assigned to the first and last element of the tuple, respectively. *middle collects all other elements into a list called middle.
This unpacking pattern is invaluable when you need to separate certain elements (like headers and footer) from the main body of data.
A start name collects the iterms left over in a list, while plain unpacking needs exactly one name per item.
"""

"""
Understanding how to unpack tuples correctly in Python can significantly clean up data handling sections of your code, making them more readable and less prone to errors.
The advanced unpacking techniques provide additional flexibility, enabling sophisticated data manipulation with minimal syntax.
"""


