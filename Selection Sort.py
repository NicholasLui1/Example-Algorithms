'''
Selection Sort
O(n^2) - Nested loops must execute.
Good sorting algorithm for small data sets (<100 items).
Finds the smallest value and swaps to correct position, like reverse bubble sort.
'''

# Selection sort function.
# arr is the array.
def selectionSort(arr):
    n = len(arr)
    
    # Iterates n amount of times and sets min index at start of new iteration.
    for i in range(n):
        minIndex = i
        
        # Starts at the next value.
        for j in range(i+1, n):
            
            # If any value is less than at the min index, moves min index to the new value.
            if arr[j] < arr[minIndex]:
                minIndex = j
        
        # If min index is not at i, will swap values.
        if minIndex != i:
            temp = arr[i]
            arr[i] = arr[minIndex]
            arr[minIndex] = temp
    return arr

# Test selection sort function.
if __name__ == "__main__":
    print("Selection Sort")
    arr = [100, 3, 1, 45, 16]
    print(f"Unsorted array: {arr}")
    selectionSort(arr)
    print(f"Sorted array: {arr}")