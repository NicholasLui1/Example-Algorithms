'''
Binary Search
O(log(n)) - Splits array in half to find key.
Array must be sorted.
Divide and conquer by splitting array, thus does not need to check every value.
'''

# Binary search function.
# arr is the array, key is the value to find,
# low is the lowest index (usually 0), hi is the highest index.
def binarySearch(arr, key, low, hi):

    # Checks to see if valid index.
    if low <= hi:

        # Find the mid index.
        mid = (low + hi) // 2

        # If value at mid index is the key, then return True.
        if arr[mid] == key:
            return True
        
        # If key less than value at mid index, check lower half.
        elif key < arr[mid]:
            return binarySearch(arr, key, low, mid-1)
        
        # If key greater than value at mid index, check upper half.
        elif key > arr[mid]:
            return binarySearch(arr, key, mid+1, hi)
    
    # If value not found, return False.
    return False

# Tests binary search function.
if __name__ == "__main__":
    print("Binary Search")
    arr = [1, 9, 43, 92, 195]
    key = 92
    val = binarySearch(arr, key, 0, len(arr)-1)
    print(arr)
    if val == True:
        print(f"The value {key} is in the array.")