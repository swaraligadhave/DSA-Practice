# Bubble Sort in Python
# Bubble Sort compares adjacent elements and swaps them if they are in the wrong order. 
# This process repeats until the array is sorted.
# Given array
arr = [5, 3, 8, 1, 2]

# Find length of array
n = len(arr)

# Traverse through the array
for i in range(n):

    # Compare adjacent elements
    for j in range(0, n - i - 1):

        # Swap if current element is greater
        if arr[j] > arr[j + 1]:
            arr[j], arr[j + 1] = arr[j + 1], arr[j]

# Display sorted array
print("Sorted array:", arr)
