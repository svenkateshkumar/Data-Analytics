# To create virtual environment
# python -m venv <venv>

# Activate the virtual environment

# <venv>\Scripts\activate.bat 

# Installation of numpy

# pip install numpy ==2.5.0

import numpy as np
print( np.__version__)


import time

start = time.perf_counter()

# Your code here
result = [x + y for x, y in zip(range(1000000), range(1000000))]

end = time.perf_counter()

print("Time taken:", end - start)

a = np.arange(1000000)
b = np.arange(1000000)

start = time.perf_counter()
result = a + b
end = time.perf_counter()

print("NumPy:", end - start)

import numpy

arr = np.array([[1, 2, 3], [4, 5, 6],[1, 2, 3], [4, 5, 6],[1, 2, 3], [4, 5, 6]])

x =np.array([1,2,3,45])
print(arr[2:3])
print(arr.dtype)
arr_copieed=x.copy
print(arr_copieed)
print(arr[0]+arr[1])


import numpy as np

arr = np.array([[1, 2, 3, 4], [5, 6, 7, 8]])

print(arr.shape)


# Two dimenisional array

import numpy as np

arr = np.array([1, 2, 3, 4, 5, 6, 7, 8, 9, 10, 11, 12])

newarr = arr.reshape(4, 3)

print(newarr)


# Joining two arrays

import numpy as np

arr1 = np.array([1, 2, 3])

arr2 = np.array([4, 5, 6])

arr = np.concatenate((arr1, arr2))

print(arr)

import numpy as np

arr1 = np.array([1, 2, 3])

arr2 = np.array([4, 5, 6])

arr = np.stack((arr1, arr2), axis=1)

print(arr)

#  Searching 
index =np.where(arr1==2)
print(index)


#  Checking the even or logic
import numpy as np

arr = np.array([10, 14, 93, 41, 8, 7])

x = np.where(arr%2 == 0)

print(arr[x])
# Sorting purposes

import numpy as np

arr = np.array([3, 2, 0, 1])

arr_str = np.array(["Cat", "Rat","Apple", 1])
arr_int = np.array([45,-29,1])
print(np.sort(arr_str))
print(np.sort(arr_int))
print(np.sort(arr))

#  Filter with numpy

import numpy as np

arr = np.array([1, 2, 3, 4, 5, 6, 7])

# Create an empty list
filter_arr = []

# go through each element in arr
for element in arr:
  # if the element is completely divisble by 2, set the value to True, otherwise False
  if element % 2 == 0:
    filter_arr.append(True)
  else:
    filter_arr.append(False)

newarr = arr[filter_arr]

print(filter_arr)
print(newarr)


import numpy as np
arr_val = np.array(['a', 'b', 'c'])
y_val = arr_val[[True, True, False]]
print(y_val)

from numpy import random

x = random.randint(10000000)

print(x)

x=random.randint(100, size=(3,5))

print(x)

from numpy import random
import numpy as np

arr = np.array([1, 2, 3, 4, 5])

random.shuffle(arr)

print(arr)
