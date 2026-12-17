# Quick Sort in Python
# Quick Sort selects a pivot element and partitions the array into elements smaller than or equal to the pivot and elements greater than the pivot.
def quick_sort(arr):

    # Base condition
    if len(arr) <= 1:
        return arr

    # Select last element as pivot
    pivot = arr[-1]

    # Store elements smaller than or equal to pivot
    left = [x for x in arr[:-1] if x <= pivot]

    # Store elements greater than pivot
    right = [x for x in arr[:-1] if x > pivot]

    # Recursively sort and combine
    return quick_sort(left) + [pivot] + quick_sort(right)


# Given array
arr = [10, 7, 8, 9, 1, 5]

# Call quick sort
sorted_arr = quick_sort(arr)

# Display sorted array
print("Sorted array:", sorted_arr)