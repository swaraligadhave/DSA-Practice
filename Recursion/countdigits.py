# Count Digits using Recursion

def count_digits(n):

    # Convert negative number to positive
    n = abs(n)

    # Base condition
    if n < 10:
        return 1

    # Recursive call
    return 1 + count_digits(n // 10)


# Given number
num = 12345

# Function call
result = count_digits(num)

# Display result
print("Number of digits:", result)
