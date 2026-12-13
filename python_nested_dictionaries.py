"""
Python - Nested Dictionaries
Nested dictionaries in Python are dictionaries that contain other dictionaries.
This structure allows for representing complex data relationships in a structured and managable way.
Nested dictionaries are frequently used in scenarios like data processing, web development (handling JSON data), and configutating settings for applications.
"""

"""
Understanding Nested Dictionaries
Nested dictionaries are useful for creating hierarchical structure of data.
They allow you to store detailed information in an organized manner.
"""

# Example - Nested Dictionary Representing a Family Tree
family_tree = {
    "Father": {
        "name": "John Doe",
        "age": 35,
        "gender": "Male",
        "Occupation": "Engineer",
        "Children": {
            "First Child": {
                "name": "Alice",
                "age": 8,
                "gender": "Female"
            },
            "Second Child": {
                "name": "Bob",
                "age": 7,
                "gender": "Male"
            }
        }
    }
}

print(family_tree)

"""
Explanation:
The family_tree dictionary includes a key "name" wiht the value "John Doe", indacating the parent's name.
The "Children" key maps to another dictionary containing individual dictionaries for each child, "Alice" and "Bob", each with their own keys for "age" and "gender".
"""

""" 
Accessing Elements in a Nested Dictionary

Accessing data within a nested dictionary required navigate through the hierarchy by chaining key accesses.
"""

# Example - Accessing Elements in a Nested Dictionary

# Defining a nested ditionary for family information
family_tree = {
    "Father": {
        "name": "John Doe",
        "age": 35,
        "gender": "Male",
        "Occupation": "Engineer",
        "Children": {
            "First Child": {
                "name": "Alice",
                "age": 8,
                "gender": "Female"
            },
            "Second Child": {
                "name": "Bob",
                "age": 7,
                "gender": "Male"
            }
        }
    }
}

# Accessing the name of the parent
father_name = family_tree["Father"]["name"]
print("The fathers name is:", father_name)

# Accessing the age of Alice, which is nested deeper
alice_age = family_tree["Father"]['Children']["First Child"]["age"]
print("The first childs age is:", alice_age)

"""
Explaination
father_name = family_tree["Father"]["name"] retrieves the name of the father directly from a high level of the family_tree dictionary.
alice_age = family_tree["Father"]['Children']["First Child"]["age"] accesses the age of Alice by navigating through the "children" dictionary and then Alice's own dictionary.

Reading a Nested Dictionary One Key at a Time - Each key in the chain opens one level of the nested dictionary until the value 8 is reached for Alice's age.

The print statements display the accessed values, showing how to retrieve data from nested dictionaries. 
"""

"""
Modifying Elements in a Nested Dictionary
Modifying data within a nested dictionary is similar to accessing it, but involves setting new values for keys.
"""

# Example - Modifying Elements in a Nested Dictionary
# In this example, we will update Alice's age in the nested dictionary.

family_tree = {
    "Father": {
        "name": "John Doe",
        "age": 35,
        "gender": "Male",
        "Occupation": "Engineer",
        "Children": {
            "First Child": {
                "name": "Alice",
                "age": 8,
                "gender": "Female"
            },
            "Second Child": {
                "name": "Bob",
                "age": 7,
                "gender": "Male"
            }
        }
    }
}

# Updating Aice's Age in the nexted dictionary
family_tree["Father"]["Children"]["First Child"]["age"] = 12
alice_age = family_tree["Father"]["Children"]["First Child"]["age"] = 12
print("Alice is age:", alice_age)

"""
Explanation:
family_tree["Father"]["Children"]["First Child"]["age"] = 12 sets Alice's age to 12. This line accesses the nested keys directly and assigns a new value to the "age" key.
The print statement displays the updated aged, confirming that the data has been modified.
"""

"""
Nested dictionaries provide a flexible and powerful way to organize and manage complex data within Python programs. 
They are integral in applications requiring detailed data modelling and provide excellent practice for handling JSON data and other hierarchical structures. 
"""