'''
Merge Sort
O(nlog(n)) - Splits up the array in half to sort it, must go through each element.
Good sorting algorithm for large data sets (>100 items).
Finds the mid point, splits array, then sorts and merges them back. Similar idea to binary search.
'''

# Merge sort function.
# arr is the array, low is the lowest index (usually 0), hi is the highest index.
def mergeSort(arr, low, hi):
    if low < hi:
        
        # Calculates the mid index and splits the array in half.
        mid = (low + hi) // 2
        mergeSort(arr, low, mid)
        mergeSort(arr, mid+1, hi)
        
        # Merges and sorts the smaller arrays into one array.
        merge(arr, low, mid, hi)
    return arr

# Merge function.
# arr is the array, low is the lowest index (usually 0),
# mid is the middle index (calculated in mergeSort function), hi is the highest index.
def merge(arr, low, mid, hi):
    
    # Creates a left and right array and hold indices for left, right, and entire array.
    left = arr[low:mid+1]
    right = arr[mid+1:hi+1]
    leftIndex = 0
    rightIndex = 0
    arrIndex = low
    
    # While there are items in both left and right arrays, pick lower value, put in original array,
    # and increment its and entire array's indices.
    while (leftIndex < len(left)) and (rightIndex < len(right)):
        if left[leftIndex] <= right[rightIndex]:
            arr[arrIndex] = left[leftIndex]
            leftIndex = leftIndex + 1
        else:
            arr[arrIndex] = right[rightIndex]
            rightIndex = rightIndex + 1
        arrIndex = arrIndex + 1
    
    # If there are any leftover items in left array, put into original array.
    while leftIndex < len(left):
        arr[arrIndex] = left[leftIndex]
        leftIndex = leftIndex + 1
        arrIndex = arrIndex + 1
    
    # If there are any leftover items in right array, put into original array.
    while rightIndex < len(right):
        arr[arrIndex] = right[rightIndex]
        rightIndex = rightIndex + 1
        arrIndex = arrIndex + 1
    return arr

# Tests merge sort algorithm.
if __name__ == "__main__":
    print("Merge Sort")
    arr = [60, 3, 35, 296, 155]
    print(f"Unsorted array: {arr}")
    mergeSort(arr, 0, len(arr)-1)
    print(f"Sorted array: {arr}")