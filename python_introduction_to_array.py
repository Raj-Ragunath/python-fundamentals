"""
Introduction to Array in Python

Arrays in Python are a collection of elements of the same type, stored in contiguous memory locations.
Unlike lists, which can store elements of different types, arrays in Python are design to handle homogeneous data types, making them more efficient for certain types of numerical computations and data storage tasks. 

Arrays are particularly useful when dealing with large volumes of data that require performance-sensitive handling. 
In Python, arrays can be handled using the array module, which provides th necessary funtionality to perform operations like traversals, insertions, deletions, searches, and updates efficiently.
"""

"""
Syntax of Array
To work with arrays in Python, you first need to import the array module.
Here's how you define an array:

import array as arr
a = arr.array('byte_code', [element1, element2, element3, ...])

'byte_code' is the type code that defines the type of array elements.
[element1, element2, element3, ...] represents the array elements.
"""

"""
Understanding Type Codes
When creating an array, the type code is crucial as it directly influences the physical size in memory and the operations allowed on the array.
Here is a table summarizing common type codes:

Type        C Type          Python Type     Minimum Size (Bytes)
'b'         signed char     int             1
'B'         unsigned char   int             1
'u'         Py_UNICODE      Unicode         2 (or 4)
                            Character
'h'         signed short    int             2
'H'         unsigned short  int             2
'i'         signed int      int             2
'I'         unsigned int    int             2
'l'         signed long     int             4
'L'         unsigned long   int             4
'f'         float           float           4
'd'         double          float           8
"""

"""
Understanding Array Indexing in Python
Array indexing is a fundemental concept in Python, as it allows you to access, modify, and manipulate elements directly by referring to their position within the array.
Each element in an array is assigned a unique index, which represents its position. 
These indicies start at 0 for the first element and increase by 1 for each subsequent element.

How Array Indexing Works
Here's a breakdown of how indexing works in arrays and how you can use it to access elements:

Positive Indexing: This is the most direct way to reference an element. The index starts at 0 for the first element, 1 for the second element, and so on up to n - 1 for the last element, here n is the number of elements in the array.
Negative Indexing: Python also supports negative indexing for arrays, which allows you to access elements from the end of the array backwards. Here, -1 refers to the last element, -2 refers to the second last, and so on.
"""

# Example of Array Indexing
# Here is a simple example to illustrate both positive and negative indexing in a Python array. 

import array as arr
# Creating an array of integer type.
a = arr.array('i', [10, 20, 30, 40, 50])

# Accessing elements using positive indexing.
print("First element:", a[0])
print("Second element:", a[1])

# Accessing elements using negative indexing.
print("Last element:", a[-1])
print("Second to last element:", a[-2])

"""
Explanation:
a[0] and a[1] : These are examples os positive indexing. a[0] accesses the first element, and a[1] accesses the second element.
a[-1] and a[-2] : These illustrate negative indexing. a[-1] accesses the last element, and a[-2] access the second last element.
"""

"""
Traverse - Printing Array Elements
Traversing an array involves accessing each element in sequence and performing an operation such as printing.
This is fundemental for displaying the array's content or for further processing of its elements.
"""

# Example - Traverse - Printing Array Elements
a = arr.array('i', [1, 2, 3, 4, 5]) # Creating an array 'a' of type 'int' with initial elements.
for element in a:
    print(element, end=' ') # Printing each element in the array separated by a space.
print()
"""
Explanation:
import array as arr : Imports the array module and gives it the alias arr for ease of use.
a = arr.array('i', [1, 2, 3, 4, 5]) : Initializes an array a with the type code 'i', indicating the elements for integers. The array initialized with the values 1, 2, 3, 4, and 5.
The for loop iterates through each element in the array a. The print function outputs each element folowed by a space, thanks to end ' ', which overrides the default newline end character.
"""

"""
Insertion - Adding Elements
Insertion involves adding an element as a specific index. This operation shifts subsequent elements to the right, modifying the array's structure.
"""

# Example - Adding Elements
import array as arr
a = arr.array('i', [1, 2, 3, 4, 5]) # Create a new array of integers.
print("Before insertion: ", a.tolist())
a.insert(1, 10) # Insert the number 10 at index 1.
print("After insertion: ", a.tolist()) # Convert to list and print the array.
print()
"""
Explanation:
a.insert(1,10) : Inserts the integer 10 at index 1. The existing element from that position onwards are shifted right.
"""

"""
Deletion - Removing Elements
Deletion removes an element at a specific index, which shifts subsequent elements to the left.
"""

# Example - Deleting Elements
import array as arr
a = arr.array('i', [1, 2, 3, 4, 5])
print("Before Deletion: ", a.tolist())
a.pop(1) # Remove element at index 1.
print("After Deletion: ", a.tolist())

"""
Explanation:
a.pop(1) : Removes the element at index 1, which is 10, from the array a.
The remaining elements shift left to fill the gap.
"""

"""
Search - Finding Elements
You can search for an element by its value to retrieve its index in the array.
"""

# Example - Searching an Array
import array as arr
a = arr.array('i', [1, 2, 3, 4, 5])
index_of_three = a.index(3) # Find the index of the element 3. Returns the index.
print("Index of 3: ", index_of_three)
"""
Explanation:
a.index(3) : Searches for the first occurence of the integer 3 in the array a and returns its index, which is 2.
"""

"""
Update - Modifying Elements
Updating an array involves changing the value of an element at a specified index.
"""

# Example - Modifying Elements in an Array

import array as arr
a = arr.array('i', [1, 2, 3, 4, 5])
print("Before update: ", a.tolist())
a[2] = 20 # Update the third element (index 2) to 20.
print("After update: ", a.tolist())

"""
Explanation
a[2] = 20 : Modified the element at index 2 (originally 3) to 20.
This operation directly alters the content of the array at the specific index, demonstrating the mutable nature of Python arrays.
"""

"""
These examples comprehensively demonstrate basic operations on arrays in Python, showing how to manipulate array data effectively. 
These operations form the foundation for working with arrays in applications that require efficient data handling.
"""