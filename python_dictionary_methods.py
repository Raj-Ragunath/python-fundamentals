"""
Python - Dictionary Methods
Dictionaries in Python are versatile data structures that allow for efficient storage and retrieval of key-value pairs.
TO facilitate various operations associated with dictionaries, Python provides a comprehensive set of methods.
These methods enhance the functionality of dictionaries, enabling manipulation, access, and modification of their contents easily.
"""

"""
Dcitionary Methods

Here is a table summarizing some of the most commonly used dictionary method along with their descriptions:

Method                      Description                                 Time Complexity
dict.clear()                Removes all elements from the dictionary.       O(1)

dict.copy()                 Returns a shallow copy of the dictionary.       O(n)

dict.fromkeys(seq, value)   Creates a new dictionary with keys from         O(n)
                            seq and values set to values.

dict.get(key, default=None) Returns the value for key if key is             O(1)
                            in the dictionary else default.

dict.items()                Returns a view of the dictionary's              O(1)
                            key-value pairs.

dict.keys()                 Returns a view of the dictionary's keys.        O(1)

dict.pop(key)               Removes the item with the specified key         O(1)
                            and returns its value. 

dict.popitem()              Removes the last inserted key-value pair        O(1)
                            and returns it.

dict.setdefault(key,        Return the value of key. Sets the value of      O(1)
default=None)               key to default if key is not in the dictionary  

dict.update(dict2)          Add dictionary dict2's key-value pairs to the   O(n)
                            dictionary

dict.values()               Returns a view of the dictionary's values.      O(1)
"""

# Example - Utilizing Basic Dictionary Methods
# In this example, we will demonstrate the use of get(), update(), and clear() methods.

# Create a dictionary
info = {"name": "John", "age": 28, "city": "New York"}

users_name = info.get('name')
users_age = info.get('city')
users_city = info.get('city')

print(f"{users_name} is a {users_age} year old male from {users_city}.")

info.update({"city":'Austin', 'phone': '111-222-3333'})
users_city = info.get('city')
print(f"{users_name} moved to {users_city}.")

info.clear()
print("Cleared Dictionary:", info)

"""
Explanation:
info.get('name') retireves the value associated with the key 'name'. If 'name' did not exist, it would return None.
info.update({'city':'Austin'}) updates the existing 'city' value and adds a new 'phone' key-value pair into the dictionary.

How update() Changes a Dictionary
A kew that already exists gets the new value. A new key is added at the end. update() changes info itself. It does not need to make a new dictionary.
update() replaces the value of an existing key and adds new keys at the end.

info.clear() removes all items from the dictionary, leaving it empty.
"""

# Example 2 - Advanced Dictionray Methods
# In this example, we will explore the use of pop(), items(), and fromkeys().

# Create a dictionary from a sequence of keys.
keys = ['a', 'b', 'c']
default_value = 2
new_dict = dict.fromkeys(keys, default_value)
print("New Dictionary:", new_dict)

# Pop an item
value_popped = new_dict.pop('b')
print("Value popped:", value_popped)
print('Dictionary after pop:', new_dict)

# Display all items
print('Items in dictionary:', new_dict.items())

"""
Explanation:
dict.fromkeys(key, default_value) creates a new dictionary with keys from the list keys and sets all their values to default_value.
new_dict.pop('b') removes the key 'b' from the dictionary and returns its value, which is displayed.
new_dict.items() returns a view of the dictionary's items, showing remaining key-value pairs.
"""

"""
These exmaples illustrate the utility of dictionary methods in managing and manipulating dictionaries efficiently. 
Understanding these methods can greatly enhance your ability to work with data structures in Python.
"""
