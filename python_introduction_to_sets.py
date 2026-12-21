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

# Example : Adding elements to a Set

# Starting with a simple set
num_set = {1,2,3}
print("Original Set:", num_set)

# Adding a single element
num_set.add(4)
print("After adding 4", num_set)

# Adding multiple elements
num_set.update([1, 2, 3, 4, 5, 6, 7, 8])
print("Updated set:", num_set)

"""
Explanation:
num_set is initialized with {1, 2, 3}
num_set.add(4) add the number 4 to the set.
num_set.update([1, 2, 3, 4, 5, 6, 7,8]) adds 5, 6, 7 and 8 to the set, as 1, 2, 3, and 4 are duplicates. This uses the update() method for adding multiple items.
"""

"""
Removing Items from a Set
Items can be removed from a set using methods like remove() or discard(). While remove() will raise an error if the item does not exist, discard() will not.
"""

# Example : Removing Elements from a Set

# Define a set
my_set = {10, 20, 30, 40, 50}
print("Initial Set:", my_set)

# Using remove() to Remove 30
my_set.remove(30)
print("Set with 30 removed:", my_set)

# Removing an element with discard()
my_set.discard(60)
print("After discarding 60:", my_set)

"""
Explanation:
my_set starts with {10, 20, 30, 40, 50}
my_set.remove(30) removes from the set.
my_set.discard(60) attempts to discard 60. Since 60 is not in the set, nothing happens and no error is raised.

Note: Use discard() when the item may be missing. Use remove() when a missing item is a mistake.
Note: remove() takes out an item that exists, discard() ignores a missing item, and remove() on a missing item raises KeyError.
"""

"""
Copying a Set
To make a copy of a set, you can use the copy() method. This creates a new set that is a copy of the original, allowing you to modify one set without affecting the other.
"""

# Example - Copying a Set
# Original Set
original_set = {'a', 'b', 'c'}
print("Original Set:", original_set)

copied_set = original_set.copy()
print("Copied Set:", copied_set)

"""
Explanation:
original_set containrs {'a', 'b', 'c'}.
copied_set = original_set.sopy() creates a copy of original_set, resulting in another set being created with the same elements.
"""

"""
Looping Through a Set
Although sets are unordered, you can still loop through the set items using a for loop. 
This can be useful for applying operations to each item.
"""

# Example - Iterating Over a Set
# Define a set
char_set = {'X', 'Y', 'Z'}
print("Character Set:", char_set)

# Loop through the set
for char in char_set:
    print("Character:", char)

"""
Explanation:
char_set is initialized with the characters {'X', 'Y', 'Z'}.
The for loop iterates through each element in the set, printing them one by one. The output order may vary, because sets are unordered.
"""

"""
This introduction to Python sets covers the basics of creating an manipulating sets, including adding and removing items, copying sets, and iterating over them. 
These operations are the basis of working with sets in Python, and they let you manage collections of unique items efficiently.
"""