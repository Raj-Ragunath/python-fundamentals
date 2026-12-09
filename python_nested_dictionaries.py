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


print("Hello")