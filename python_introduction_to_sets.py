"""
Introduction to Set in Python
Python sets are collections that are both unordered and unindexed.
This means that items have no fixed order, and you cannot access an item by its position.
Sets are used to store multiple items in a single variable.
Sets store only unique elements, so they are particularly useful for mathematical operations such as unions, intersections, differences, and symmetric differences.


Sets in Python
S = {1, True, "Hello", 2.3}

Sets are unordered, meaning they do no maintain data order.
Sets are heterogeneous: Sets can contain elements having different data types.
Sets contain unique elements: Sets do not store duplicates of elements, duplicates are not allowed.
"""

"""
Defining a Set
Sets in Pytohn can be defined by enclosing elements within curly braces {}, or by using the built-in set() function.
A set automatically removes any duplicate entries, keeping only unique elements.
"""

# Example : Defining a Set
# Define a set using curly braces.
fruit_set = {'apple', 'banana', 'cherry', 'apple'}
print("Fruit Set:", fruit_set) # Duplicates will be automatically removed.

# Defin a set using the set() funciton.
color_set = set(['red', 'blue', 'red', 'green'])
print("Color Set:", color_set)

"""
Explanation:
fruit_set is defined with duplicates (i.e. 'apple' appears twice) which are removed when the set is created, resulting in the set {'apple', 'banana', 'cherry'}
color_set uses the set() function with a list that includes duplicates, which are removed when the set is created.
"""

"""
Updating a Set
Sets a mutable, meaning you can add items after the set has been created.
The add() method adds a single element, and the update() method can add multiple elements (from another set, list, or any iterable).

"""