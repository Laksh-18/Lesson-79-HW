import numpy as np

# Create an array consisting of linearly spaced elements between 0 and 9
arr = np.linspace(0, 9, 10, dtype=int)
print("Original array:")
print(arr)
print()

# Replace all odd numbers with -1 without modifying the original array
new_arr = np.where(arr % 2 == 1, -1, arr)
print("Array with odd numbers replaced by -1:")
print(new_arr)
print()

# Convert the original 1D array into a 2D array with two rows
arr_2d = arr.reshape(2, 5)
print("2D array with two rows:")
print(arr_2d)
print()

# Find the sum of all even numbers in the original array
even_sum = 0
for num in arr:
    if num % 2 == 0:
        even_sum += num

print("Sum of all even numbers:")
print(even_sum)