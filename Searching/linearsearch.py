# Linear Search in Python

# Given array
arr = [10, 20, 30, 40, 50]

# Element to search
target = 30

# Initially, element is not found
found = False

# Traverse through the array
for i in range(len(arr)):

    # Check whether current element matches target
    if arr[i] == target:

        print("Element found at index:", i)

        found = True

        # Stop searching once element is found
        break

# If element is not found
if not found:
    print("Element not found")