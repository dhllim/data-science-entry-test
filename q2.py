def find_and_replace(lst, find_val, replace_val):
   
    # Validate lst must be in the list. Otherwise return as exit
    if not isinstance(lst, list):
        return -1
    
    # Create a new list with replacements
    modified_list = []
    for item in lst:
        if item == find_val:
            modified_list.append(replace_val)
        else:
            modified_list.append(item)
    
    return modified_list


# Task 2
# Invoke the function "find_and_replace" using the following scenarios:
# - [1, 2, 3, 4, 2, 2], 2, 5
# - ["apple", "banana", "apple"], "apple", "orange"

print(find_and_replace([1, 2, 3, 2, 4], 2, 5))
## output as below
 Output: [1, 5, 3, 5, 4]


print(find_and_replace(["apple", "banana", "apple"], "apple", "orange"))
## output as below
Output: ["orange", "banana", "orange"]