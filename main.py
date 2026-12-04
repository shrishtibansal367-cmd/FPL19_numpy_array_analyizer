import numpy as np

# Read number of elements
n = int(input("Enter n: "))

# Read integers
numbers = list(map(int, input().split()))

# Create NumPy array
arr = np.array(numbers)

# Display maximum, minimum and mean
print("Maximum:", np.max(arr))
print("Minimum:", np.min(arr))
print("Mean: {:.2f}".format(np.mean(arr)))

# Display elements at indices 1, 3, 5, ...
print("Elements at odd indices:", arr[1::2])

# Add 5 to every element
result = arr + 5

print("Array after adding 5:", result)