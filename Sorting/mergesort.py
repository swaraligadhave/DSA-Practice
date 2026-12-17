# Merge Sort in Python
# Merge Sort uses the Divide and Conquer technique. 
# It divides the array into smaller parts, sorts them and merges them into one sorted array.
def merge_sort(arr):

    # Base condition: array with 0 or 1 element is sorted
    if len(arr) <= 1:
        return arr

    # Find middle position
    mid = len(arr) // 2

    # Divide array into two halves
    left = merge_sort(arr[:mid])
    right = merge_sort(arr[mid:])

    # Merge both sorted halves
    return merge(left, right)


def merge(left, right):

    result = []

    i = 0
    j = 0

    # Compare elements from both arrays
    while i < len(left) and j < len(right):

        if left[i] < right[j]:
            result.append(left[i])
            i += 1
        else:
            result.append(right[j])
            j += 1

    # Add remaining elements from left array
    result.extend(left[i:])

    # Add remaining elements from right array
    result.extend(right[j:])

    return result


# Given array
arr = [38, 27, 43, 3, 9, 82, 10]

# Call merge sort function
sorted_arr = merge_sort(arr)

# Display sorted array
print("Sorted array:", sorted_arr)

