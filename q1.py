def swap(x, y):
    # Check if both values are numeric (int eg. 3 or float eg. 3.1)
    if not (isinstance(x, (int, float)) and isinstance(y, (int, float))):
        return -1
    
    # Swap values using only x and y
    x, y = y, x

    # Print swapped values
    print("Swapped values:", x, y)


# Task 2
# Invoke the function "swap" using the following scenarios:
# - "Apple", 10
# - 9, 17

swap("Apple", 10)
# note that Apple" is not numeric. Thereafter Output:
Result: -1


swap(9, 17)
# Both are numeric. Thereafter Output:
Swapped values: 17 9
