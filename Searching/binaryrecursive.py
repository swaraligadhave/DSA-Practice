# Recursive Binary Search
# Recursive Binary Search uses a function that calls itself to search the left or right half of a sorted array.

def binary_search(arr, low, high, target):

    # Base condition: element not found
    if low > high:
        return -1

    # Calculate middle index
    mid = (low + high) // 2

    # Check if middle element matches target
    if arr[mid] == target:
        return mid

    # Search in the right half
    elif arr[mid] < target:
        return binary_search(arr, mid + 1, high, target)

    # Search in the left half
    else:
        return binary_search(arr, low, mid - 1, target)


# Sorted array
arr = [10, 20, 30, 40, 50, 60]

# Element to search
target = 40

# Call the function
result = binary_search(arr, 0, len(arr) - 1, target)

# Display result
if result != -1:
    print("Element found at index:", result)
else:
    print("Element not found")