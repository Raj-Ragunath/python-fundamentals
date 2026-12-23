"""
Introductions to Functions in Python
Functions are fundemental building blocks in any Python program.
Functions organize code into managable parts, which makes code easier to reuse, easier to read, and less repetitive.
Functions allow programmers to split complex processes into smaller, managable tasks.
This modular approach, where a program is built from separate parts, makes debugging and development simpler.
It also helps teamwork, because several programmers can work on separate functions in the same project.

Why Functions are Important:
Modularity: Functions split code into logical parts, and each part can perform a specific task independently of the rest of the program.
Reusability: Once a function is written, it can be used repeatedly throughout a program and even across multiple programs without rewriting code.
Scoping: Functions help define a scope for variables (the part of the program where a variable can be used), making it easier to track where each variable is used and modified. 
"""

"""
Defining a Function
A function in Python is defined using the def keyword, followed by a function name, parentheses, and a colon.
The indented block of code following the colon is executed each time the function is called.

def func_name(parameters):
    # Statements
    return val

Where:
def - is the key word used to initialize functions
func_name - is the name of the function
parameters - represents the functions parameters / inputs.
# Statements - represents the code to execute in the function.
return val - Represents returning a value from the function.
"""

# Example - Defining a Simple Function

def greeting(name):
    print(f"Hello {name}! How are you!")

greeting('Adam')
"""
Explanation:
The function greet is defined using def greet():
Inside the function, the print() function is called to display a greeting message.
"""

"""
Calling a Function
Calling a function involves using the function name followed by parentheses. 
This executes the function and any code within it.
"""

# Example - Calling the greet() Function

def greet():
    print("Hello, welcome to Python Functions")

greet()

"""
Explanation:
greet() calls the function greet, which executes its code block and prints the greeting message.
"""

"""
Function with Return Value
Functions can return values using the return keyword. 
This allows the function to procude a result that can be stored in a variable or used in expressions. 
"""

# Example - Function with Return Values
# The following function calculates the square of a number and returns the result.

def square_number(num):
    return num ** 2

result = square_number(3)
print("The square of the number 3 is:", result)

"""
Explanation:
def square_number(number) defines a function with one parameter, number.
return num ** 2 calculates the square of the input and returns it.
result = square_number(3) calls the square_number function with 3 as the argument, and the returned value is stored in result.
The print statement outputs the result of the function call.
"""

"""
Function Parameters
Parameters are specified in the function definition. They act as placeholders for the values that you pass into the function when you call it.
"""

# Example - Function Parameters
# The following is a function that takes two parameters and prints their sum

def add_two_number(a, b):
    print("Sum: ", a + b)

add(5,3)

def sum_of_two(number_one, number_two):
    return number_one + number_two

addition_result = sum_of_two(3,4)
print("The result from the addition is:", addition_result)

"""
Explanation:
def add(a,b) Defines a function add that requires two parameters a and b.
print("Sum:", a + b) calculates the sum of a and b and prints it.
add(5, 3) calls the add function with 5 and 3 as arguments. 
"""

"""
Pass Statement with Function
The pass statement is used as a placeholder for future code. 
When the pass is used, nothing happens.
However, the statement keeps the function from being empty, and an empty function would raise an error.
"""

# Example - Using pass in Functions

def empty_function():
    pass

empty_function()

"""
Explanation:
def empty_function(): Defines a function named empty_function.
pass inside the function means that no operation will be executed, but it keeps the function syntactically valid.
"""

"""
This introduction covers the basics of defining, calling, and using functions in Python, including how to handle return values and parameters.
Functions are critical for writing clean, efficient, and modular code in Python.
"""