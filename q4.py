def string_reverse(s):
    """
    Task 1
    - Create a function that reverses a given string (s).
    - s must be a string.
    - Return the reversed string.
    """
    if not isinstance(s, str):
        return -1  # Return -1 if input is not a string
    return s[::-1]  # Reverse the string using slicing
   

# Task 2
# Invoke the function "string_reverse" using the following scenarios:
# - "Hello World"
# - "Python"

print(string_reverse("Hello World"))   
# Output as below: 
"dlroW olleH"

print(string_reverse("Python"))       
# Output as below: 
"nohtyP"