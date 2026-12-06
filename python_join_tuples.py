"""
Python - Join Tuples

Joining tuples in Python can be achieved through several methods, each serving different use cases and performance considerations.
This lesson explores various ways to combine multiple tuples into a single tuple, which is useful in many contexts such as data aggregation, functional programming, or when preparing data for processing. 
"""

"""
Joining Python Tuples using a For Loop
Using a for loop to join tuples is straightforward but less efficient compared to other methods. 
It involves iterating over a collection of tuples and concatenating each with the next.
"""

# Example - Joining Tuples Using a For Loop
# Define a list of tuples
tuple_list = [(1,2), (3,4), (5,6)]

#Initialize an empty tuple
joined_tuple = ()

for tuple in tuple_list:
    joined_tuple += tuple

print("Joined tuple:", joined_tuple)

"""
Explanation:
Start with an empty tuple joined_tuple.
Iteratively concatenate each tuple from tuples_list to joined_tuple using the += operator, which effectively extends the tuple with elements from the next tuple.

Note: Each pass of the loop builds a new tuple, and joined_tuple moves to it. 

joined_tuple before    +   tuple    joined_tuple after
()                         (1,2)    (1,2)
(1,2)                      (3,4)    (1,2,3,4)
(1,2,3,4)                  (5,6)    (1,2,3,4,5,6)
"""

"""
Join Python Tuples using the "+" Operator
The + operator is the simplest and most common method for joining two tuples. It directly concatenates two tuples into one.
"""

# Example - Using the "+" Operator

tuple_one = (1, 2, 3)
tuple_two = (4, 5, 6)
concatenated_tuple = tuple_one + tuple_two
print("Concatenated tuple:", concatenated_tuple)

"""
Explanation:
concatenated_tuple = tuple_one + tuple_two : Concatenates tuple_one and tuple_two into concatenated_tuple.
"""

"""
Join Python Tuples using the sum() Method
The sum() method can be used to join a collection of tuples by starting with an empty tuple as the initial value. This method is typically more efficient than a for loop for joining a list of tuples.
"""

# Example - Using sum() method

tuple_list = [(1,2), (3,4), (5,6)]
tuple_joined_bu_sum = sum(tuple_list, ())
print("All joined using the sum() method:", tuple_joined_bu_sum)

"""
Explanation:
The sum() function iterates over tuples_list and concatenates each tuple to the initial tuple (), resulting in a single combined tuple.
"""

"""
Join Python Tuples Using List Comprehension
List comprehension offers a flexible way to handle and transformer lists and tuples.
It can be particularly useful for joining tuples because it allows for compare and expressive handling of elements from multiple tuples in a single readable line.
This method is efficient when you need to concatenate multiple tuples into one tuple, especially when the structure of each tuple is consistent.
"""

# Example - Using List Comprehension
tuple_list = [(1,2), (3,4), (5,6)]
# Use list comprehension to flatten a list of tuples and convert to a tuple.
flattened_tuple = tuple(item for subtuple in tuple_list for item in subtuple)
print("Flattened Tuple using List Comprehension:", flattened_tuple)  # Output: Flattened Tuple using List Comprehension: (1, 2, 3, 4, 5, 6)

"""
Explanation:
1. Defining the Tuples List:
    tuples_list = [(1,2), (3,4), (5,6)] : Here we define a list that contains three tuples. Each tuple contains two integers of elements. 
2. List Comprehension Logic:
    The expression begins with tuple(...), indicating that the result of the list comprehension will be converted into a tuple.
    
    item for subtuple in tuples_list for item in subtuple:

    This is the list comprehension used to flatten the list of tuples.
        for subtuple in tuples_list : This outer loop iterates over each tuple in tuples_list. On each iteration, subtuple takes the value of the current tuple being processed (i.e. (1,2), then (3,4), and so on).
        for item in subtuple : For each tuple referred to be subtuple, this inner loop iterates over its elements. item takes on each value within the current subtuple sequentially.

The items collected by the inner loop ar gathered into a single squence by the outer expression tuple(...), effectively flattening the structure.
"""

"""
Joining tuples in Python can be accomplished through several efficient and straightforward methods, each suitable for different scenarios depending on the size of the data and the specific use case. 
Whether using the simple + operator, the powerful sum() function, or a more flexible list comprehension, these techniques provide robust solutions for combining tuple data in Python.
"""
