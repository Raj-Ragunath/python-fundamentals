"""
Python - Set Methods
Python sets come with many methods for working with set data efficiently.
With these methods, you can add and remove elements, compare sets, and perform mathematical set operations.
"""

"""
Set Methods
Here is a table of the most commonly used set methods along with their descriptions:

Method                          Description 
add()                           Adds an element to the set, if it is not already present.
clear()                         Empties the set, removing all elements.
copy()                          Creates a copy of the set that is independent of the original.
difference()                    Returns a new set containing elements in the first set but not the other sets.
difference_update()             Modifies the set by removing elements found in other sets.
discard()                       Removes specified element from the set if it is present.
intersection()                  Returns a new set with elements found in the set and all other sets.
intersectoin_update()           Updates the set by keeping only elements found in it and in all other sets.
isdisjoint()                    Returns True if two sets have no elements in common.
issubset()                      Checks if the set if a subset of another set (every element of the set is also in the other set) and returns True if so.
issuperset()                    Checks if the set if a superset of another set (the set contains every element of the other set) and returns True if so.
pop()                           Removes and returns an arbitrary element from the set (Python chooses which one); raises KeyError if the set is empty.
remove()                        Removes a specified element from the set, raises KeyError if not present. 
symmetric_difference()          Returns a new set with elements in either the set or the other set, but not in both.
symmetric_difference_update()   Updates the set with elements in either the set or the other set, but not in both.
union()                         Returns a new set with all elements from the set and all the other sets.
update()                        Adds all elements from other sets to the set.
"""

# Example 1: Using Basic Set Methods
# In this example, we will demonstrate the use of add(), remove(), and clear() methods.
# Create a set
sports = {'Basketball', 'Football', 'Soccer'}

# Adding an element to the set
sports.add('Tennis')
print("Set with Tennis added:", sports)

# Removeing an element fron the set.
sports.remove('Basketball')
print("Set with Basketball removed:", sports)

# Clearing the set
sports.clear()
print("Set cleared:", sports)

"""
Explanation:
sports.add('Tennis') adds 'Tennis' to the set, demonstrating how to include new elements.
sports.remove('Basketball') removes 'Basketball' from the set, showing element removal by value.
sports.clear() removes all elements, emptying the set entirely.
"""

# Example 2: Using Advanced Set Methods
# In this example, we explore union, intersection, and difference methods. 

set_a = {1, 2, 3, 4}
set_b = {3, 4, 5, 6}

# Union of sets
union_result = set_a.union(set_b)
print("Union of sets:", union_result)

# Interesection of sets
intersection_result = set_a.intersection(set_b)
print("Interesction of set_a and set_b:", intersection_result)

# Difference of sets
difference_result = set_a.difference(set_b)
print("Difference ot set_a and set_b:", difference_result)

"""
Explanation:
union_result = set_a.union(set_b) calculates the union, combining elements from both sets without duplication.
intersection_result = set_a.intersection(set_b) finds the intersection, identifying common elements between the two sets.
difference_result = set_a.difference(set_b) computes the difference, showing elements unique to set_a. 
"""

"""
These examples show how to use some of the basic set methods in Python to change and compare sets efficiently. 
These operations are cruicial for data analysis and mathematical computations involving sets. 
"""