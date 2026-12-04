"""
Python - Add and Remove List Items

Manipulating list items in Python involves a set of methods designed to add or remove elements effeciently. 
Understanding how to use these methods is essential for data manipulation, allowing for dynamic adjustments to list contents based on application requirements.
"""

"""
Adding Items to Lists
Python provides several methods to add items to lists, each serving different purposes.

Method      Description
append()    Adds an item to the end of the list.
insert()    Inserts an item at a specified position, and all items to the right of the inserted item are shifted to suit.
extend()    Adds all elements of an iterable (like another list) to the end of the list.
remove()    Removes the first matching elements (which is passed as an argument) from the list.
pop()       Removes the element at the specified position in the list, and returns it. If no index is specified, pop() removes and returns the last item.
clear()     Removes all items from the list, resulting in an empty list.
"""

# Example - List Methods
print("Add and Remove List Method Examples")
my_list = [1, 2, 3, 4, 5]

print("append()")
print("Before my_list.append(6):", my_list)
my_list.append(6)
print("After my_list.append(6):", my_list)
print()

print("insert()")
print("Before my_list.insert(0,10):", my_list)
my_list.insert(0,10)
print("After my_list.insert(0,10):", my_list)
print()

print("extend()")
second_list = [5, 4, 3, 2, 1, 10]
print("Before my_list.extend(second_list):", my_list)
my_list.extend(second_list)
print("After my_list.extend(second_list):", my_list)
print()

print("remove()")
print("Before my_list.remove(5):", my_list)
my_list.remove(5)
print("After my_list.remove(5):", my_list)
print()

print('pop')
print("Before my_list.pop(2):", my_list)
my_list.pop(2)
print("After my_list.pop(2):", my_list)
print()

print('pop - without parameter - pops at the end')
print("Before my_list.pop():", my_list)
my_list.pop()
print("After my_list.pop():", my_list)
print()

print("clear()")
print("Before my_list.clear():", my_list)
my_list.clear()
print("After my_list.clear():", my_list)

"""
Explanation
my_list.append(6) - Adds 6 to the end of the my_list list.
my_list.insert(0,10) - Inserts 10 at the index 0 in my_list, and shifts all other elements right of this index to the right.
my_list.extend(second_list) - Adds the elements of second_list to the end of my_list and extends my_list accordingly.
my_list.remove(5) - Removes the first occurances of 5 in my_list, keeps all other instances.
my_list.pop(2) - Pops and returns the element associated with index 2 of my_list.
my_list.pop() - Pops and returns the last element in my_list.
my_list.clear() - Clears all the elements in my_list and makes it an empty list. Empties the list, removing all items.
"""

"""
These methods provide robust options for managing the contents of lists in Python.
By adding and removing items, you can tailor list operations to fit specific needs in data processing and manipulation tasks.
"""
