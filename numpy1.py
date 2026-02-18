

import numpy as np

arr = np.array([1, 2, 3, 4, 5])

print(arr)

print(type(arr))

p2::

import numpy as np

arr = np.array((1, 2, 3, 4, 5))

print(arr)


p3::

import numpy as np

arr = np.array(42)

print(arr)

p4::

import numpy as np

arr = np.array([1, 2, 3, 4, 5])

print(arr)

p5::

import numpy as np

arr = np.array([[1, 2, 3], [4, 5, 6]])

print(arr)

p6::

import numpy as np

arr = np.array([[[1, 2, 3], [4, 5, 6]], [[1, 2, 3], [4, 5, 6]]])

print(arr)

p7::

import numpy as np

a = np.array(42)
b = np.array([1, 2, 3, 4, 5])
c = np.array([[1, 2, 3], [4, 5, 6]])
d = np.array([[[1, 2, 3], [4, 5, 6]], [[1, 2, 3], [4, 5, 6]]])

print(a.ndim)
print(b.ndim)
print(c.ndim)
print(d.ndim)

p8::

import numpy as np

arr = np.array([1, 2, 3, 4], ndmin=5)

print(arr)
print('number of dimensions :', arr.ndim)

p9::

import numpy as np

arr = np.array([1, 2, 3, 4])

print(arr[0])

p10::

import numpy as np

arr = np.array([1, 2, 3, 4])

print(arr[1])

p11::

import numpy as np

arr = np.array([1, 2, 3, 4])

print(arr[2] + arr[3])

p12::

import numpy as np

arr = np.array([[1,2,3,4,5], [6,7,8,9,10]])

print('2nd element on 1st row: ', arr[0, 1])

p13::

import numpy as np

arr = np.array([[1,2,3,4,5], [6,7,8,9,10]])

print('5th element on 2nd row: ', arr[1, 4])

p14::

import numpy as np

arr = np.array([[[1, 2, 3], [4, 5, 6]], [[7, 8, 9], [10, 11, 12]]])

print(arr[0, 1, 2])

p15::

import numpy as np

arr = np.array([[1,2,3,4,5], [6,7,8,9,10]])

print('Last element from 2nd dim: ', arr[1, -1])

p16::

import numpy as np

arr = np.array([1, 2, 3, 4, 5, 6, 7])

print(arr[1:5])

p17::

import numpy as np

arr = np.array([1, 2, 3, 4, 5, 6, 7])

print(arr[4:])

p18::

import numpy as np

arr = np.array([1, 2, 3, 4, 5, 6, 7])

print(arr[:4])

p19::

import numpy as np

arr = np.array([1, 2, 3, 4, 5, 6, 7])

print(arr[-3:-1])

p20::

import numpy as np

arr = np.array([1, 2, 3, 4, 5, 6, 7])

print(arr[1:5:2])