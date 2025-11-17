def check_divisibility(num, divisor):
    """
    Task 1
    - Create a function to check if the number (num) is divisible by another number (divisor).
    - Both num and divisor must be numeric.
    - Return True if num is divisible by divisor, False otherwise.
    """
   # Check if both inputs are numeric
    if not (isinstance(num, (int, float)) and isinstance(divisor, (int, float))):
        return False  # Or raise an error if preferred
  # Avoid division by zero
    if divisor == 0:
        return False
    
    # Check divisibility
    return num % divisor == 0

# Task 2
# Invoke the function "check_divisibility" using the following scenarios:
# - 10, 2
# - 7, 3

result1 = check_divisibility(10, 2)
print(result1)
#output as below:
True


result2 = check_divisibility(7, 3)
print(result2)  
# output as below:
False