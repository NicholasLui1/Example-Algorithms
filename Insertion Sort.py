'''
Insertion Sort
O(n^2) - Two loops executed, but if nearly sorted then its O(n) since second loop runs less.
Good sorting algorithm for small data sets (<100 items).
Starts at second element, then moves up larger values and places smaller value in correct place, like sorting cards.
'''

# Insertion sort function.
# arr is the array.
def insertionSort(arr):
    
    # Starts at second element and copies it, sets j one element back.
    for i in range(1, len(arr)):
        key = arr[i]
        j = i - 1
        
        # Loop only executes if element at index j is less than key.
        while (j >= 0) and (key < arr[j]):
            
            # Moves the larger value up and reduces index j.
            arr[j+1] = arr[j]
            j = j - 1
        
        # Moves the key (smaller value) to correct spot.
        arr[j+1] = key
    return arr

# Tests insertion sort function.
if __name__ == "__main__":
    print("Insertion Sort")
    arr = [55, 35, 60, 1, 109]
    print(f"Unsorted array: {arr}")
    insertionSort(arr)
    print(f"Sorted array: {arr}")