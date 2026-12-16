# Insertion Sort in Python
# Insertion Sort takes one element at a time and inserts it into its correct position in the already sorted part of the array.
# Given array
arr = [12, 11, 13, 5, 6]

# Start from second element
for i in range(1, len(arr)):

    # Store current element
    key = arr[i]

    # Previous index
    j = i - 1

    # Shift elements greater than key to the right
    while j >= 0 and arr[j] > key:
        arr[j + 1] = arr[j]
        j = j - 1

    # Insert key at correct position
    arr[j + 1] = key

# Display sorted array
print("Sorted array:", arr)