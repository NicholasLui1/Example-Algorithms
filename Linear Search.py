'''
Linear Search
O(n) - Has to check for the item one by one.
Array can be unsorted or sorted.
Checks one by one.
'''

# Linear search function.
# arr is the array, key is the value to find.
def linearSearch(arr, key):

    # Loops through array until key is found.
    for i in range(len(arr)):

        # If key is in array, returns True.
        if key == arr[i]:
            return True
        
    # If key not in the array, returns False.
    return False

# Tests linear search function.
if __name__ == "__main__":
    print("Linear Search")
    arr = [1, 3, 50, 15, 8, 100]
    key = 15
    val = linearSearch(arr, key)
    print(arr)
    if val == True:
        print(f"The value {key} is in the array.")