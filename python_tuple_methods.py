"""
Python - Tuple Methods
Tuples in Python come with a limited set of methods compared to lists.
This limitation stems from their immutability; however, the methods available are highly useful for specific tasks such as counting elements or finding their position.
This lesson will explore the methods associated with tuples.
"""

"""
Tuple Methods
Method      Description                                 Time Complexity
count()     Returns the count of how many times a       O(n)
            specified value appears in the tuple.
index()     Finds the first occurence of a specified    O(n)
            value within the tuple and returns its 
            index.

These methods are particularly useful for querying tuple contents, enabling developers to perform inspections and analysis on tuple data efficiently.
"""

# Example 1 - Using count()
# Define a tuple with repeated elements
fruit_tuple = ('apple', 'banana', 'cherry', 'apple', 'cherry')

# Count the occurences of 'apple'
apple_count = fruit_tuple.count('apple')
print("The fruit_tuple has", apple_count, "occurence of 'apple'")

# Count the occurences of 'cherry'
cherry_count = fruit_tuple.count('cherry')
print("The fruit_tuple has", cherry_count, "occurence of 'cherry'")

"""
Explanation:
fruit_tuple.count('apple') : Calculated how many times 'apple' appears in fruit_tuple.
fruit_tuple.count('cherry') : Similarly, calculates the occurences of 'cherry' in the tuple.
"""

# Example - Using Index()
fruit_tuple = ('apple', 'banana', 'cherry', 'apple', 'cherry')

first_apple_index = fruit_tuple.index('apple')
print("The index of the first occurence of 'apple' is:", first_apple_index)

first_banana_index = fruit_tuple.index('banana')
print("The index of the first occurence of 'banana' is:", first_banana_index)

first_cherry_index = fruit_tuple.index('cherry')
print("The index of the first occurence of 'cherry' is:", first_cherry_index)

#first_avacado_index = fruit_tuple.index('avacado')
#print("The index of the first occurence of 'avacado' is:", first_avacado_index)

"""
Explanation:
fruit_tuple.index("banana") : Finds the first occurence of 'banana' in fruit_tuple and returns its index.
fruit_tuple.index("cherry") : Finds the first occurence of 'cherry' and returns its index. Even though 'cherry' appears twice, only the index of its first appearance is return.
fruit_tuple.index("avacado") : If the element being searched for does not exist in the tuple, a ValueError is thrown.
"""

"""
While tuples in Python do not support a borad range of methods due to their immutable nature, the count() and index() methods provide essential functionality for working with tuple data.
These methods allow developers to query the contents of tuples efficiently, supporting operations that involve data retrieval and analysis without the need for modification.
"""