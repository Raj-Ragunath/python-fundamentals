"""
Python - Array Methods
Array methods in Python are integral for manpulating collections of homogeneous data.
These method allow for various operations such as adding elements, clearing the array, making copies, and more, making arrays highly versatile for data manipulation tasks.
Properly utilizing these methods can signficantly enhance data handling and processing efficiency in Python applications.
"""

"""
Array Methods
Here's a summary of some common array methods:

Method          Description                                     Time Complexity
append()        Appends a new item to the end of the array,         O(1)
                increasing its size by one.
clear()         Eliminates all items from the array,                O(1)
                resulting in and empty array.
copy()          Creates and returns a new array that contains       O(n)
                the same items as the original.
count()         Counts and returns the frequency of a specified     O(n)
                item in the array.
extend()        Adds multiple items from another iterable (like     O(k)
                a list) to the end of the array.
index()         Finds and returns the position of the first         O(n)
                occurence of a specified item.
insert()        Inserts an item at a designated position within     O(n)
                the array.
pop()           Removes the item at a given position in the         O(1) for ast item
                array, or the last item if no index is provided.    O(n) for other positions
remove()        Deleted the first occurence of a specified item     O(n)
                from the array.
reverse()       Reverses the order of the items in the array,       O(n)
                in place.
sorted()        Orders the items of the array in ascending or a     O(n log n)
                custom order.
"""

# Example - Array Methods

import array as arr
a = arr.array('i', [1, 2, 3, 4, 5])
print("Beginning Array:", a.tolist())
a.append(6)
print("After Appending 6:", a.tolist())
a.clear()
print("After clearning the array:", a.tolist())
a = arr.array('i', [1, 2, 3, 4, 5])
print("Rebuilt Starting Array:", a.tolist())
#b = a.copy()
#print("Original Array:", a.tolist(), "Copied Array:", b.tolist())
