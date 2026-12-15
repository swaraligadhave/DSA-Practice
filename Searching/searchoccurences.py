# Find all occurrences of an element
# Finds all indexes where the given element occurs in an array.

arr = [10, 20, 30, 20, 40, 20, 50]

# Element to search
target = 20

# Store matching indexes
positions = []

# Traverse the array
for i in range(len(arr)):

    # Check whether element matches target
    if arr[i] == target:
        positions.append(i)

# Display all matching positions
if positions:
    print("Element found at indexes:", positions)
else:
    print("Element not found")