"""
Introduction to Tuple in Python

Tuples in Python are immutable sequences, used to store multiple items in a single variable.
Tuples are similar to lists but are immutable, meaning their contents cannot be changed after they are created.
This immutability makes tuples a reliable data structure for storing data that must not be modified, and they are often used for data integrity and threading where objects need to be unchanged.

Tuples in Python
T = (1, True, "Hello", 2.3)

Where:
Ordered : Tuples maintain the order of data insertion.
Immutable : You can't update tuple elements.
Heterogeneous : Tuple can contain elements having different data types.
Contains Duplicate : Tuples can caontain duplicate elements.
"""

"""
Defining a Tuple
Tuples are defined by placing a sequence of values separated by commas, with or without the use of parentheses. 
This is known as tuple packing.
"""

# Example - In this example, we will define a tuple using parentheses and without them.
# Defining a tuple with parentheses
my_tuple = (1, 2, 3, 4, 5)
print("Tuple with parentheses:", my_tuple)

# Defining a tuple without using parentheses
another_tuple = 'apple', 'banana', 'cherry'
print("Tuple without parentheses:", another_tuple)

"""
Explanation:
my_tuple uses parentheses to define the tuple.
another_tuple demonstrates tuple packing without parentheses, automatically creating a tuple from the provided items.
"""

"""
Accessing a Tuple Element
Elements in a tuple can be accessed via their index, similar to lists.
The indexing starts at 0.
"""

# Example
# In this example, we will access elements from a tuple using positive indexing.
my_tuple = (1, 2, 3, 4, 5)

# Accessing elements in a tuple
print("First element using positive indexing:", my_tuple[0])
print("Second element using positive indexing:", my_tuple[1])
print("Third element using positive indexing:", my_tuple[2])
print("Forth element using positive indexing:", my_tuple[3])
print("Fifth element using positive indexing:", my_tuple[4])
print()
print('Last element using negative indexing:', my_tuple[-1])
print('2nd Last element using negative indexing:', my_tuple[-2])
print('3rd Last element using negative indexing:', my_tuple[-3])
print('4th Last element using negative indexing:', my_tuple[-4])
print('5th Last element using negative indexing:', my_tuple[-5])

"""
Explanation:
my_tuple[0] accesses the first element of my_tuple, which is 1.
my_tuple[1] accesses the second element of my_tuple, which is 2.
my_tuple[2] accesses the third element of my_tuple, which is 3.
my_tuple[3] accesses the first element of my_tuple, which is 4.
my_tuple[4] accesses the first element of my_tuple, which is 5.

my_tuple[-1] accesses the last element of my_tuple, which is 5.
my_tuple[-2] accesses the 2nd last element of my_tuple, which is 4.
my_tuple[-3] accesses the 3rd last element of my_tuple, which is 3.
my_tuple[-4] accesses the 4th last element of my_tuple, which is 2.
my_tuple[-5] accesses the 5nd last element of my_tuple, which is 1.
"""

"""
Updating a Tuple Element

Since tuples are immutable, their elements cannot be changed directly.
However, you can simulate updating by converting a tuple to a list, changing the list, and converting it back to a tuple
"""

# Example - Updating a Tuple
my_tuple = (1, 2, 3, 4, 5)
print("Before updating tuple:", my_tuple)
# Convert to list to update it
my_list = list(my_tuple)
my_list.append(6)
updated_tuple = tuple(my_list)
print("After updating tuple:", updated_tuple)

"""
Explanation:
The tuple is converted to a list to allow for assignment.
The element 6 is appeneded to the end of the list.
The list is converted back to a tuple, reflecting the update.

The tuple is copied into a list, the list is changed, and a tuple tuple is built from the list while my_tuple stays the same.
"""

"""
Loop Through the Tuple
Iterating over a tuple uses a for-loop to access each item individually.
"""

# Example - Looping Through the Tuple
my_tuple = (1, 2, 3, 4, 5)
for item in my_tuple:
    print(item, end = " ")

"""
Explanation:
The for loop iterates over each element in my_tuple, printing them on the same line separated by spaces.
"""

"""
Tuple Operators
Operators in Python can be used with tuples to perform concatenation, repetition, and membership tests.
These operations are similar to those used with lists but are applied to tuples, which are immutable.

Here is a summary of operators that can be used with tuples:

Operator        Description
+               Concatenates two tuples into a new tuple.
*               Repeats the contents of a tuple a given number of times
in              Checks if an element exists within the tuple.
not in          Checks if an element does not exist within the tuple.
"""

# Example - Demonstrating Tuple Operators
tuple1 = (1, 2, 3)
tuple2 = (4, 5, 6)

concatenated_tuple = tuple1 + tuple2
print("Concatenated Tuple:", concatenated_tuple)

repeated_tuple = tuple1 * 3
print("Repeated Tuple:", repeated_tuple)

tuple_contains_three = 3 in tuple1
print("The tuple contains the number 3:", tuple_contains_three)

tuple_does_not_contain_seven = 7 not in tuple1
print("The tuple does not contain the number 7:", tuple_does_not_contain_seven)

"""
Explanation:
Concatenation: Combines tuple1 and tuple2 into concatenated_tuple
Repetition: Creates repeated_tuple by repeating tuple1 three times.
Membership tests: Checks for the presence of 3 in tuple1 and the absence of 7 in tuple1.
"""

"""
Slicing the Tuple
Slicing allows you to create a new tuple by extracting elements from an existing tuple based on their indices. 

How slicing works:

Positive indexing: Starts from the beginning of the tuple with index 0 and goes up to n-1 for n elements.
Negative indexing: Starts from the end of the tuple with index -1 for the last element, -2 for the second last element, and so forth.
"""

# Example - Slicing Tuples
my_tuple = (1, 2, 3, 4, 5, 6, 7, 8, 9, 10)

positive_slice = my_tuple[2:7]
print("my_tuple slices from index 2 to 7:", positive_slice)

negative_slice = my_tuple[-8:-3]
print("my_tuple sliced from index -8 to -3:", negative_slice)

"""
Explanation:
Positive Slice : Extracts elements from index 2 to 6 (Index 7 is not included).
Negative Slice : Achieves the same result using negative indexing, starting from the end.
"""

"""
This lesson has covered essential aspects of tuples in Python, from basic operations and slicing to the nuances of tuples operators and flexibility of tuple syntax.
Understanding these concepts provides a solid foundation for using tuples effectively in Python programming.
"""