# Product of Array Elements using Recursion
# Multiplies all elements of an array using recursion.
def product(arr, n):

    # Base condition
    if n == 0:
        return 1

    # Multiply current element with remaining elements
    return arr[n - 1] * product(arr, n - 1)


# Given array
arr = [2, 3, 4, 5]

# Function call
result = product(arr, len(arr))

# Display result
print("Product of array elements:", result)