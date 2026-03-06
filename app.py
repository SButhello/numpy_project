import numpy as np

# # python list
# list_1 = [1,2,3,4,5.0]
# print('LIST: ', list_1)

# # turn a list or dataset into a numpy array
# my_array = np.array(list_1)

# print('ARRAY: ', my_array)
# print(type(my_array))
# print(type(my_array[3]))
# print(type(my_array[4]))

# np.array  
# #output <function numpy.array>

# a = np.array([1,2,3]) 
# print (a)

# my_d_array = np.array([
#     [1, 2, 3],
#     [4, 5, 6]     
# ])

# print(my_d_array)
# print(my_d_array[0,1])
# print(my_d_array[1,2])
# print(my_d_array[0:2,1])
# print(my_d_array[0:1,1])
# print(my_d_array[0:3,1])

# print(np.random.rand())
# print(np.random.rand(3))
# print('\n')
# print(np.random.randn())
# print(np.random.randn(3))

# print(np.random.randint(20,25))
# print(np.random.randint(100, 105))
# print(np.random.randint(100, size=(5)))
# print(np.random.randint(100, size=(5,3))) # Generate a 2-D array with 3 rows, each row containing 5 random integers from 0 to 100
# print('\n')

# Generates random samples from a given sequence.
# print(np.random.choice([1,2,3,4,5]))

# print('\n')
# # Shuffles a sequence in place.
# arr = [1,2,3,4,5]
# print(np.random.shuffle(arr)) # returns None shuffles in place
# print(np.random.permutation(arr)) # returns new shuffled copy

# import numpy as np
# # Create a 1D numpy array
# arr = np.array([1, 2, 3, 4, 5])
# # Indexing: Access a specific element in the array
# element = arr[2] # Returns the element at index 2 (which is 3)
# print(element)
# # Slicing: Access a range of elements in the array
# slice = arr[1:4] # Returns elements at indices 1, 2, and 3
# print(slice)

# import numpy as np
# # Create a 1D numpy array
# arr = np.array([1, 2, 3])
# # Perform arithmetic operations
# sum_arr = arr + 1  # Element-wise sum with scalar 1
# prod_arr = arr * 2 # Element-wise product with scalar 2
# div_arr = arr / 2  # Element-wise division with scalar 2
# # Print the results
# print(sum_arr)
# print(prod_arr)
# print(div_arr)


# Create a 1D numpy array
# arr = np.array([1, 2, 3, 4, 5])
# # Perform aggregate functions
# arr_sum = np.sum(arr) # Sum of all elements
# arr_mean = np.mean(arr) # Mean of all elements
# arr_min = np.min(arr) # Minimum value
# arr_max = np.max(arr) # Maximum value

# # Print the results
# print(arr_sum, arr_mean, arr_min, arr_max, sep=',' )

# import numpy as np
# Create a 2D numpy array
# matrix = np.array([[1, 2, 3], [4, 5, 6]])
# # Transpose the matrix using numpy's attribute
# transposed_matrix = matrix.T
# # Reshape the transposed matrix into a 3x2 matrix
# reshaped_matrix = transposed_matrix.reshape(2, 3)
# # Print the original matrix, transposed matrix, and reshaped matrix
# print("Original Matrix:")
# print(matrix)
# print(transposed_matrix)
# print(reshaped_matrix)


# import numpy as np

# A = np.array([[1, 2], [3, 4]])
# B = np.transpose(A)
# print(B)

# import numpy as np
# a = np.array([1, 2, 3, 4, 5])
# b = np.array([2, 2, 3, 3, 5])
# c = a == b
# print(c)


# import numpy as np
# arr = np.array([33, 2, 3,56,58,96,4,6,9,])

# print("Is 3 in the array?")
# print(3 in arr)
# print("The index of the minimum value:")
# print(np.argmin(arr))
# print("The index of the maximum value:")
# print(np.argmax(arr))


import numpy as np
# Example 1: Count non-zero elements in a 1D array
arr_1d = np.array([0, 5, 0, 8, 0, 3, 7, 0])
nonzero_count_1d = np.count_nonzero(arr_1d)

print("1D Array:", arr_1d)
print("Number of Non-Zero Elements:", nonzero_count_1d)

# Example 2: Count non-zero elements in a 2D array
arr_2d = np.array([[0, 2, 0, 4],
          [5, 0, 0, 8],
          [0, 0, 3, 0]])
nonzero_count_2d = np.count_nonzero(arr_2d)
print("2D Array:")
print(arr_2d)
print("Number of Non-Zero Elements:", nonzero_count_2d)



