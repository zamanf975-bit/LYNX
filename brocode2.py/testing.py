import numpy as np 

array=np.array([1,2,3,4,5])
# array = array*2
# print(array)
# print(np.__version__)
print(type(array))
array1=np.array([[1,2,3],
                [4,5,6],
                [6,7,8]])
print(array1.ndim)
print(array1.shape)
print(array1[0,0]) #index(multidimensional)
a=np.array([[[1,2,3],[4,5,6]],[[6,7,8],[9,5,4]]])
print(a.ndim)
print(a.shape)
b=np.array([1,3,556,6,7,7,], ndmin=6)
print(b)
print(f"num of dimension {b.ndim}")
# NumPy Array Indexing
print(array[4])
print(array[3]+array[4])
print(b.shape)
print("2nd element of row 2 : " , array1[1,1])
f=np.array([[1,2,3,4,5,6,7,8],[868,8688,6,6,7,67,6,5]])
print("6th element of row 2: ", f[1,5] )