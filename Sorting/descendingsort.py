# Sorting in Descending Order using Bubble Sort

arr = [10, 40, 20, 50, 30]

n = len(arr)

# Traverse the array
for i in range(n):

    # Compare adjacent elements
    for j in range(n - i - 1):

        # Swap if left element is smaller
        if arr[j] < arr[j + 1]:
            arr[j], arr[j + 1] = arr[j + 1], arr[j]

# Display descending order
print("Descending order:", arr)