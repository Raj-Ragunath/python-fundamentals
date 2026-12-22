"""
Python - Set Operations
Sets in Python not only manage unique collections of items but can also support various mathematical operations like union, insersection, and difference.
These operations are useful for comparing sets and for getting data you need from the result of each comparison.
"""

"""
Union
The union of two sets is a set containing all elements from both sides, without duplicates. 
The union operation can be performed using the union() method or the | operator.
"""

# Example - Union of Two Sets
# Define two sets
set_one = {1, 2, 3}
set_two = {3, 4, 5}

# Union of set_one and set_two
union_set = set_one.union(set_two)
print("Union set of set_one and set_two:", union_set)

# Alternative method using the | operator:
union_set_operator = set_one | set_two
print("Union using the | operator:", union_set_operator)

"""
Explanation
set_one and set_two share some elements, and each set also has elements that the other set does not.
set_one.union(set_two) computes the union, resulting in {1, 2, 3, 4, 5}
The | operator is an alternative that gives the same result.
"""

"""
Intersection
The intersection of two sets is a set containing only the elements that are common to both sets.
The intersection operation can be performed using the intersection() method or the & operator.
"""
# Example - Intersection of Two Sets
# Define two sets
set_one = {1, 2, 3}
set_two = {3, 4, 5}

# Intersection of set_one and set_two
intersection_set = set_one.intersection(set_two)
print("Intersection Set:", intersection_set)

# Intersection of set_onw and set_two with & Operator
intersection_operator_set = set_one & set_two
print("Intersection Set with Operator:", intersection_operator_set)

"""
Explanation:
set_one.intersection(set_two) computes the intersection, resulting in {3}, which is the common element in both sets.
The & operator is a shorter way to write the intersection method, and it gives the same result.
"""

"""
Difference
The difference between two sets is a set containing elements that are in the first set but not in the second set.
This operator finds elements that only the first set has. 
The difference operation can be performed using the difference() method ot the - operator,
"""

# Example - Difference of Two Sets
# Define two sets
set_one = {1, 2, 3}
set_two = {3, 4, 5}

# Difference of set_one and set_two
difference_set = set_one.difference(set_two)
print("Difference Set:", difference_set)

# Difference of set_onw and set_two with & Operator
difference_operator_set = set_one - set_two
print("Difference Set with Operator:", difference_operator_set)

"""
Explanation:
set_one.difference(set_two) calculates the difference, resulting in {1, 2}, which are the elements unique to set_one not found in set_two.
The - operator is another way to express the difference, with the shorter syntax and the same result. 
"""

"""
These set operations are basic tools in Python for working with complex relationships between data and for data analysis.
By understanding how to perform unions, intersections, and differences, you can effectively manage and manipulate sets in your applications. 
"""