"""
Python - List Methods
Lists in Python are equipped with a variety of methods designed to facilitate the manipulation of their contents.
These methods provide functionalities for adding items, removing items, sorting, and more, making lists highly versatile for managing collections of data in Python programs.
"""

"""
List Methods
Here's a table summarizing common list methods.

Method                  Description                                 Time Complexity
append(obj)             Adds an item obj to the end of the list.    O(1)

clear()                 Empities the list, removing all its items.  O(1)

copy()                  Create a duplicate of the list.             O(n)

count(obj)              Tallies the occurence of obj within the     O(n)
                        list.
extend(seq)             Merges another iterable seq into the list.  O(k)

index(obj)              Finds the first appearance of obj and       O(n)
                        returns its position.
insert(index, obj)      Inserts obj at the specified index.         O(n)

pop(obj=list[-1])       Extracts and returns the item at obj        O(1) for last item
                        index, defaults to the last item.           O(n) for other positions
remove(obj)             Inverts the order of items in the list.     O(n)

reverse()               Inverts the order of items in the list.     O(n)

sort([func])            Organizes the list items. If func is        O(n log n)
                        provided, it uses this function for sorting
"""

# Example - List Methids
numbers = [1, 2, 3, 4, 5]

"""
These examples highlights how list methods can be utilized to manage and manipulate list data effectively.
By using these built-in method, Python developers can perform a wide range of list operations effectively and intuitively.
"""