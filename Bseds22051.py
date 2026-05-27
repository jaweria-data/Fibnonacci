# Question no 1
def fibonacci(n):
    if n <= 1:
        return n
    else:
        return fibonacci(n-1) + fibonacci(n-2)

n = 7
result = fibonacci(n)
print("Fibonacci number at position", n, "is", result)

# Question no2
def binary_search(arr, low, high, x):
    if high >= low:
        mid = (high + low) // 2
        if arr[mid] == x:
            return mid
        elif arr[mid] > x:
            return binary_search(arr, low, mid - 1, x)
        else:
            return binary_search(arr, mid + 1, high, x)
    else:
        return -1

arr = [1005, 1010, 1022, 1043, 1065, 1088]
x = 1043
result = binary_search(arr, 0, len(arr)-1, x)
if result != -1:
    print("Element is present at index", str(result))
else:
    print("Element is not present in array")

# Question no 3
def sum_of_n(n):
    if n == 0:
        return 0
    else:
        return n + sum_of_n(n - 1)

n = 5
result = sum_of_n(n)
print("Sum of first", n, "natural numbers is", result)

# Question no 4

def find_smallest(numbers):
    smallest = numbers[0]
    for num in numbers:
        if num < smallest:
            smallest = num
    return smallest

numbers = [34, 15, 88, 2, 23]
smallest_num = find_smallest(numbers)
print("The smallest number is:", smallest_num)