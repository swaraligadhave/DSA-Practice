# Binary Search in Python
# Binary Search repeatedly divides a sorted array into two halves to find the target element.

# Sorted array
arr = [10, 20, 30, 40, 50, 60, 70]

# Element to search
target = 50

# Initialize starting and ending positions
low = 0
high = len(arr) - 1

# Repeat until search range becomes empty
while low <= high:

    # Find middle index
    mid = (low + high) // 2

    # Check if middle element is the target
    if arr[mid] == target:

        print("Element found at index:", mid)
        break

    # If target is greater, search right half
    elif arr[mid] < target:
        low = mid + 1

    # If target is smaller, search left half
    else:
        high = mid - 1

# Execute if the loop finishes without finding target
else:
    print("Element not found")