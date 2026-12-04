"""
Introduction to Lists in Python
Lists in Python are dynamic arrays that can hold a variety of object types.
This differs significantly from arrays, which typically require all elements to be of the same type, 
unless you're using a specific array type like those from the NumPy library.

Python lists are mutable, meaning they can be alterted after creation, and they are capable of growing and shrinking as items are added or removed.
The flexibility and comprehensive set of methods associated with Python lists make them ideal for many programming tasks, from simple data aggregation to complex algorithms.
"""

"""
Creating a list
Lists are defined by enclosing a comma-separated sequence of objects in square brackets [].
This makes them both easy to read and write, and capable of holding a mix of any type of objects.
"""

# Example - Creating a List
# Creating a list with multiple data types
my_list = [1, "Hello", 3.14, True]
print(my_list) # Output: [1, 'Hello', 3.14, True]

"""
Explanation:
The list my_list is defined with an integer, a string, a float, and a boolean as its elements, showcasing the versatility of list data types.
"""

"""
Accessing List
Accessing elements in a list is done through indexing, which allows you to retrieve individual items based on their position in the list.
Python provides both positive and negative indexing methods, making it versatile in how elements can be accessed:

Positive Indexing: This starts from the beginning of the list, with the first element being index 0, the second element being index 1, and so on up to the (n-1)th index for the nth element. This is the standard way to index in many programming languages.
Negative Indexing: This starts from the end of the list, where -1 is the index of the last element, -2 is the index of the second-last element, and so-forth. This method is particularly useful for quickly accessing elements at the end of the list without needing to know the exact length.
"""

# Example - Accessing Elements in a List
# Define a list with multiple types of elements
my_list = [1, 'Hello', 3.14, True]

# Accessing elements using positive indexing
print("First element (Positive Index):", my_list[0])
print("Second element (Positive Index)", my_list[1])
print("Third element (Positive Index)", my_list[2])
print("Forth element (Positive Index)", my_list[3])
print("What happens when we access index 5? IndexError") 
print()
print("First element (Negative Index):", my_list[-1])
print("Second element (Negative Index):", my_list[-2])
print("Third element (Negative Index):", my_list[-3])
print("Forth element (Negative Index):", my_list[-4])
print("What happens when we access index 5? IndexError")

"""
Explanation:
my_list[0], my_list[1], my_list[2], and my_list[3] utilize positive indexing to access the first, second, third and forth elements of the list, 1, 'Hello', 3.14, and True, respectively.
my_list[-1], my_list[-2], my_list[-3], and my_list[-4] utilize negative indexing to access the last element, second to last element, third to last element, and forth to last elements of the list, True, 3.14, 'Hello', and 1, respectively. 
The negative indexing method is handy for quickly referring to items at the end without counting through the entire list.
"""

"""
Updating a List
Lists can be updated by direct assignment to an indexed position.
Additionally, Python allows slicing to update multiple elements at once.
"""

# Example - Updating a List

my_list = [1, 'Hello', 3.14, True]

print("Before updating a single element:", my_list)
my_list[0] = 99
print("After updating the first element:", my_list)

replacement_slice = [1, 2.0, 3, "four", 5, False]
print("Before updating a multiple elements:", my_list)
my_list[2::] = replacement_slice
print("After updating a multiple elements:", my_list)

"""
Explanation:
my_list[0] = 99 : This line updates the first element from 1 to 99.
my_list[2::] = [1, 2.0, 3, "four", 5, False] : This line updates multiple elements in the array, starting from index 2.
"""

"""
Joining Lists
Joining lists in Python involves concatenating or combining multiple lists into a single list.
This can be done using the + operator, or the extend() method, depending on whether you want to create a new list of modify an existing one.
"""

# Example - Joining Lists
# Define two lines
list_one = [1, 2, 3]
list_two = [4, 5, 6]

# Joining lists using the + operator.
combined_list = list_one + list_two
print("Combined list with the + operator:", combined_list) # Output: [1, 2, 3, 4, 5, 6]

# Join lists using extend() method

list_one.extend(list_two)
print("List after extend():", list_one) # Output: [1, 2, 3, 4, 5, 6]

"""
Explanation:
combined_list = list_one + list_two : Creates a new list by concatenating list_one and list_two.
list_one.extend(list_two): Modifies list_one by appending elements from list_two to it. Unlike using +, extend() modifies the list in space.
"""

"""
Slicing a List
Slicing in Python allows you to create a new list by extracting a portion of an existing list.
You can specify where to start and end the slice, and also how bid the step between each item in the slice should be.
"""

# Example - Slicing a List
full_list = [0, 1, 2, 3, 4, 5, 6, 7, 8, 9]

# Slice using positive indexes
positive_slide = full_list[2:7]
print("Positive Slice:", positive_slide) # Output: [2, 3, 4, 5, 6]

# Slice using negative indexes
negative_slice = full_list[-8:-3]
print("Negative Slice:", negative_slice) # Output: [2, 3, 4, 5, 6]

"""
Explanation:
positive_slice = full_list[2:7] : Extracts elements from index 2 to 6 (inclusive of start, exclusive of end).
negative_slice = full_list[-8:-3] : Uses negative indexing to achieve the same result, demonstrating an alternative method particularly useful when working from the end of the list. 
"""

"""
Looping Through a List
Looping through a list is done using a for loop, which allows you to access each item in the list individually.
"""

# Example - Looping Through a List
# Define a list
simple_list = ['apple', 'banana', 'cheery']

# Loop through the list
for fruit in simple_list:
    print("Fruit:", fruit) # Output will print each fruit on a new line.

"""
Explanation:
The for loop iterates over each element in simple_list, and the print function outputs each element (fruit) in turn.
"""

"""
List Operators
List operators in Python provide convenient ways to manipulate lists, including combining lists, repeating their contents, and checking for the presence of elements.
There operators are integral to efficient list handling in various programming scenarios.

Here is a table summarizing the list operators available in Python, each with a brief explanation:

Operator    Description
+           Concatenates two lists, joining them end-to-end.
*           Repeats the list a specified number of times
in          Checks if an element exists within the list
not in      Checks if an element does not exist within the list.
"""

first_list = [1, 2, 3]
second_list = [4, 5, 6]

concatenated_list = first_list + second_list
print("First List + Second List:", concatenated_list)

repeated_list = first_list * 3
print("First List * 3:", repeated_list)

is_present = 3 in first_list
print("Is 3 in the First List?:", is_present)

is_not_present = 7 not in first_list
print("Is 4 not in the First List?:", is_not_present)

"""
Explanation:
first_list + second_list : This line concatenates first_list and second_list, creating a new list that includes elements from both lists in the order they appear.
first_list * 3 : Repeats first_list three times, effectively tripling the list's contents in the new list.
3 in first_list : Evalautes to True if 3 is found anywhere in the first_list.
7 not in list_a : Evaluates to True if 7 is not found anywhere is first_list.
"""

"""
These operators are fundemental tools for performing quick and effective operations on lists, 
making them essential for data manipulation and condition checks in Python programs. 
"""