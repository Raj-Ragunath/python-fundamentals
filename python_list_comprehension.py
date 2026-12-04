"""
Python - List Comprehension
List comprehension in Python is a powerful and concise way to create lists by performing operations on existing lists or other iterable collections.
List comprehensions provide a succinct and efficient means to generator lists compared to traditional loops and conditional logic.
"""

"""
Why We need List Comprehension?

Traditionally, to create a new list from an existing one, you would use a for-loop to iterate through the elements, apply a transformation or conditiona, and append the result to a new list. 
This way of doing things can be verbose and less efficient, especially with large data sets.
"""

# Example - Creating a new list using a for-loop
numbers = [1, 2, 3, 4, 5]
squared_numbers = []

print("Numbers:", numbers)
for number in numbers:
    squared_numbers.append(number ** 2)
print("Squared numbers:", squared_numbers)

"""
Issues with the Tranditional Approach:
Verbose : Multiple lines are needed to perform a simple transformation
Inefficient : The append operation within a loop can slow down execution for large lists.
"""

"""
List Comprehension
List comprehension condenses the process of iterating over an iterable and applying expressions into a single, readable line.
This not only cleans up the code but can also enhace performance.

Syntax of a List Comprehension:
new_list = [x**2 for x in range(8) if x % 2 == 0]

Where:
x**2            is the Expression for Output
x               is the Iterator
range(8)        is the Iterable
if x % 2 == 0   is the Condition (Optional)

That is, the syntax of a list comprehension is:
[expression for item in iterable if condition]

Explanation:
expression : The output expression producing elements of the new list from the items of the iterable (e.g. item**2).
for item in iterable : A for-loop over any iterable (list a list, tuple, or string) that serves as the source.
if condition : An optional conditional to filter items from the iterable.
"""

# Example 1 - Simple List Comprehension
# Creating a list of squared numbers from an existing list.

numbers = [1, 2, 3, 4, 5]
squared_numbers = [number ** 2 for number in numbers]
print("Squared Numbers with list comprehension:", squared_numbers)

"""
Explanation:
numbers = [1, 2, 3, 4, 5] : Define the original list of numbers.
[number**2 for number in numbers] : Squares each number in the numbers list and collects the results into a new list called squared_numbers.
The print statement outputs the squared numbers.
"""

# Example 2 - Conditional List Comprehension
# Creating a list of squares numbers, but only for even numbers.

numbers = [1, 2, 3, 4, 5, 6, 7, 8, 9, 10]
squared_even_numbers = [number ** 2 for number in numbers if number % 2 == 0]
print("Squared even numbers, complied with list comprehension:", squared_even_numbers)

"""
Explanation:
if number % 2 == 0 : Filters the list to include only even numbers.
The expression number ** 2 is executed only for numbers that satisfy the condition.
"""

# Example 3 - Complex Expressions
# Generate a formatted String list using numbers.
numbers = [1, 2, 3, 4, 5]
formatted_strings = [f"The number {number} squared is {number**2}" for number in numbers]
print("Formatted Strings:", formatted_strings)

for string in formatted_strings:
    print(string)

"""
Explanation:
Each element in numbers is formatted into a string that describes the number and its square.
The list comprehension includes a formatted string as the expression.
"""

"""
List comprehensions simplify the creation and manipulation of lists in Python by reducing the complexity and verbosity of loops and conditional logic.
List comprehensions are not only syntacyially elegant but also computationally efficient, making them an essential tool for Python developers engaged in data manipulation and processing tasks.
"""