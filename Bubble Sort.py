'''
Bubble Sort
O(n^2) - Nested loops must execute.
Good sorting algorithm for small data sets (<100 items).
Bubbles up the largest values.
'''

# Bubble sort function.
# arr is the array.
def bubbleSort(arr):
    n = len(arr)
    
    # Iterates n amount of times.
    for i in range(n):
        
        # Bubbles up the largest number, then the second largest, etc.
        for j in range(n-i-1):
            
            # If right value is less then left value, swap values.
            if arr[j] > arr[j+1]:
                temp = arr[j]
                arr[j] = arr[j+1]
                arr[j+1] = temp
    return arr

# Tests bubble sort function.
if __name__ == "__main__":
    print("Bubble Sort")
    arr = [32, 100, 35, 9, 88]
    print(f"Unsorted array: {arr}")
    bubbleSort(arr)
    print(f"Sorted array: {arr}")