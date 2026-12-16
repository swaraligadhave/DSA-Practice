# Selection Sort in Python
# Selection Sort finds the smallest element from the unsorted part and places it at the correct position.
# Given array
arr = [64, 25, 12, 22, 11]

# Find length of array
n = len(arr)

# Traverse through the array
for i in range(n):

    # Assume current index has minimum element
    min_index = i

    # Find the smallest element in remaining array
    for j in range(i + 1, n):

        if arr[j] < arr[min_index]:
            min_index = j

    # Swap minimum element with current element
    arr[i], arr[min_index] = arr[min_index], arr[i]

# Display sorted array
print("Sorted array:", arr)