'''
Quick Sort
O(nlog(n)) - Splits up array by a pivot point to sort it, but if bad pivot point chosen becomes O(n^2).
Good sorting algorithm for large data sets (>100 items).
Finds a pivot point, spilts array around it, merges array back together.
'''

# Quick sort function.
# arr is the array, low is the lowest index (usually 0), hi is the highest index.
def quickSort(arr, low, hi):
    if low < hi:
        
        # Finds the pivot index and splits array. The sorts and merges them back together.
        pivotIndex = partition(arr, low, hi)
        quickSort(arr, low, pivotIndex)
        quickSort(arr, pivotIndex+1, hi)
    return arr

# Partition function.
# arr is the array, low is the lowest index (usually 0), hi is the highest index.
def partition(arr, low, hi):

    # Pivot is set at the lowest index value. Sets left and right indices.
    pivot = arr[low]
    left = low + 1
    right = hi
    done = False

    # Will find left side value larger than pivot and right side value less than pivot.
    while not done:
        while (left <= right) and (arr[left] <= pivot):
            left = left + 1
        while (right >= left) and (arr[right] >= pivot):
            right = right - 1

        # If left and right indices switch sides, done with sorting. Else, swap values.
        if left > right:
            done = True
        else:
            temp = arr[left]
            arr[left] = arr[right]
            arr[right] = temp
    
    # Last swap and returns pivot index.
    temp = arr[low]
    arr[low] = arr[right]
    arr[right] = temp
    return right

# Tests quick sort algorithm.
if __name__ == "__main__":
    print("Quick Sort")
    arr = [100, 365, 2, 1, 90]
    print(f"Unsorted array: {arr}")
    quickSort(arr, 0, len(arr)-1)
    print(f"Sorted array: {arr}")