"""
Introduction to Dictionary in Python
Dictionaries in Python are powerful data structures that store data in key-value pairs.
Each key is unique and acts as an identifier for its corresponding value, making dictionaries ideal for fast data retrieval without the need for indexing positions.

Unlike lists or tuples, dictionaries are unordered collections, meaning that data is not held in any particular order.
This characteristic of dictionaries makes dictionaites optimized for scenarios where items are to be sorted and retrieved solely by keys, a common requirement in various applications like data analysis, caching algorithms, and more.

Dictionaries are flexible in that keys can be any immutable data type, typically strings or numbers, and values can be any type of object: numbers, string, lists, or even other dictionaires.
"""

"""
Define a Dictionary
A dictionary in Python can be created by placing a comma-separated list of key-value pairs within braces {}, with a colon separating each key from its value.

student_ages = {'Alice' : 22, 'Bob' : 25, 'Eve' : 19}

Where 'Alice', 'Bob', and 'Eve' are keys, and 22, 25, and 19 are their respective values.
"""

# Example - Defining a Dictionary

student_ages = {'Alice' : 22, 'Bob' : 25, 'Eve' : 19}
print(student_ages)

"""
Explanation:
student_ages is a dictionary where each key is a student's name and the value is their age. The keys are strings, and the values are integers, demonstrating the ability to use different types are values.
The dictionary is printed, showing each key-value pair.

Note on Keys: Dictionary keys must be immutable. This means you can use types like string, numbers, or tuples as dictionary keys but not lists, dictionaries, or other mutable types.
"""

"""
Access Element from Dictionary

Accessing elements in a dictionary is done by using the keys.
You can access a value by referring to its keys in sqaure [] brackets, or by using the get() method, which provides a way to avoid errors if the key is not found.
"""

# Example : Accessing Elements in a Dictionary

student_ages = {'Alice':22, 'Bob':25, 'Eve': 19}

# Accessing dictionary elements
alice_age = student_ages['Alice']
print("Alice's age is:", alice_age)

# Using get() to access elements
bob_age = student_ages.get('Bob')
print("Bob's age is:", bob_age)

# Using get() with default value if key is not found.
charlie_age = student_ages.get('Charlie', 'Not Found')
print("Carlie's age is:", charlie_age)

"""
Explanation:
student_ages['Alice'] directly retireves the age of Alice using her name as the key.
student_ages.get('Bob') also retireves the age of Bob, but using the get() method which is safer in cases where the key might not exist.
student_ages.get('Charlie', 'Not Found') demonstrates using get() with a default value, providing 'Not Found' if the key 'Charlie' does not exist in the dictionary.
"""

"""
Update Dictionary
Updating a dictionary can involve changing the value of associated with a specific key or adding new key-value pairs to the dictionary. 
This is straightforward and is done directly by assigning a new value to a key or using methods like update().
"""

# Example - Updating a Dictionary
stuent_ages = {'Alice':22, 'Bob':25, 'Eve':19}

# Updating an existing key. Updating Alice's age to 33
student_ages['Alice'] = 33
print('Updating student ages:', student_ages)

# Updating an existing key using the update method
student_ages.update({'Alice':35})
print('Updating student ages:', student_ages)

# Adding new Dictionary key-value pairs:
student_ages['Tom'] = 45
print('Updating student ages with Tom:', student_ages)

# Addnew new Ditionary key-value pairs using update():
student_ages.update({'Jeff':60})
print('Updating student ages with Jeff:', student_ages)

"""
Explanation:
student_ages['Alice'] = 33 : Updates the values of Alice to 23. This direct assignment changes the value for the key 'Alice' within the dictionary.
student_ages['Tom'] = 45 : Adds a new student Tom with the age of 45 to the dictionary, demonstrating how new entries are added.

Assigning to an existing key replaces its value, while assigning to a new key adds a pair.
"""

"""
Remove Key-Value Pair from Dictionary
To remove a key-value pair from a dictionary, you can use the pop() method, which removes the key and returns the value, or the del statement if you do no need the removed value.
"""

# Example - Removing a Key-Value Pair from a Dictionary
student_ages ={'Alice':22, 'Bob':25, 'Eve':19, 'Jeff':35}

alice_value = student_ages.pop('Alice')
print("Student ages without Alice", student_ages)
print('Alice item:', alice_value)

del student_ages['Bob']
print("Student ages without Bob", student_ages)

"""
Explanation:
pop() : This method removes 'Alice' from student_ages and returns her age, which is stored in alice_age.
del : This statement removes 'Bob' from student_ages without returning the value.

pop() removes a pair and returns the value, while del removes a pair and returns nothing.
"""

"""
Copy Dictionary
Copying a dictionary is essential when you need to modify a copy without changing the original dictionary.
This can be done using the copy() method or dict() cunstructor.
"""

# Example - Copying a Dictionary

original_dict = {"Alice":22, "Bob":25, "Eve":19, "Jeff": 35}
# Creating a shallow copy of the dictionary
copied_dict = original_dict.copy()
print("This is a shallow copy of the original dictionary:", copied_dict)

#We can modify the copied dictionary without affecting the original one:
copied_dict['Alice'] = 24
print("Original Dictionary:", original_dict)
print("Copied Dictionary, with Alice update:", copied_dict)

"""
Explanation:
copy() : Creates a shallow coppy of original_dict, allowing for modifications to copied_dict without affecting original_dict.
"""

"""
Loop Through the Dictionary
Iterating over a dictionary can be done in several ways: you can loop through the keys, the values or both (key-value pairs)
"""

# Example - Iterating Through a Dictionary
iterate_dict = {'Alice':22, 'Bob':25, 'Eve':19, 'Jeff': 35}
# We can iterate over the dictionary to access just the keys using the .keys() method.
for key in iterate_dict.keys():
    print('Key:', key)

# We can iterate over the dictionary to access just the values using the .values() method
for value in iterate_dict.values():
    print('Value:', value)

# We can also iterate over the dictionary to get the key-value pairs (i.e. items())
for key, value in iterate_dict.items():
    print(f"{key} is {value} years old")

"""
Explanation:
keys() : This method returns the dictionary keys, allowing for iteration over all the keys in the dictionary.
values() : This method returns the dictionary values, allowing for iteration over all the values in the dictionary.
items() : This method returns key-value pairs, allowing for iteration over both elements simutaneously.
"""

"""
Python Dictionary Operators
While dictionaries in Python do not support operations like concatenation or mupltiplication as lists do, they are equipped with operators to text for membership.
These operators are essential for checking the presence or absence of keys in dictionaries efficiently.

Dictionary Operators
Here's a summary of the operators that can be applied to dictionaries:
Operator        Description
in              Returns True if the specified key is present in the dictionary.
not in          Returns True if the specified is not present in the dictionray.
|               It takes union of two dictionaries

These operators are particularly useful for conditionally executing code based on the existence of keys in a dictionary.
"""

# Example - Using Dictionary Operators
membership_dict = {'Alice':23, 'Charlie': 21}
membership_dict_two = {"Alice": 24, "Bpb":35}

is_alice_present = 'Alice' in membership_dict 
print("Is Alice Present in the dictionary?:", is_alice_present)
is_bob_missing = 'Bob' not in membership_dict
print("Is Bob NOT Present in the dictionary?", is_bob_missing)
print("The union of two membership dictionaries:", membership_dict | membership_dict_two)

"""
Explanation:
'Alice' in membership_dict : This line checks if the key 'Alice' exists within membership_dict. It returns True because 'Alice' is indeed a key in the dictionary.
'Bob' not in membership_dict : This like checks if 'Bob' is not a key in membership_dict. It returns True because there is no entry for 'Bob' in the dictionary.

This use of dictionary operators provides a quick and efficient way to check for the existence of keys, allowing for robust data handling and decision-making processes in your programs.
These operators enhance the utility of dictionaries by providing simple syntax for common tasks.
"""