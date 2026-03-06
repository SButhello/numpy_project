

import numpy as np

#-----------------------------------------------------------
                #Task 1
#----------------------------------------------------------


n = [2,3,4,5,6,7]

my_array = np.array(n)
arr_int32 = np.array(my_array, dtype=np.int32)
print(my_array)
print(arr_int32.dtype)


c = [2.0, 4.5, 5.9,8.0]
my_array = np.array(c)
arr_float64 = np.array(my_array, dtype=np.float64)
print(my_array)
print(arr_float64.dtype)

#------------------------------------------------------------
             #Task 2
#-----------------------------------------------------------

my_array = np.array([1,2,3,4,5])
print(my_array)


my_arr = np.array([[7, 8], [9, 10], [11, 12]])
print(my_arr)

#------------------------------------------------------------
              #Task 3
#------------------------------------------------------------

arr1 = np.array([4,5,6,7,8])
arr2 = np.array([2,3,4,5,6])

sum_total = arr1 + arr2
print(sum_total)

sub_total = arr1 - arr2
print(sub_total)

multi_total = arr1 * arr2
print(multi_total)

div_total = arr1 / arr2
print(div_total)


#-------------------------------------------------------------------

dot_product = np.dot(arr1, arr2)

print("Dot product of arr1 and arr2 is:", dot_product)

mean_num = np.mean(arr1)
median_num = np.median(arr1)
dev_num = np.std(arr1)

print(mean_num)
print(median_num)
print(dev_num)
