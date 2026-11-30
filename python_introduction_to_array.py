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
Negative Indexing: Python also supports negative indexing for arrays, which allow
"""