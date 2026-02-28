import numpy as np
#Array creations 
# array=np.array([1,2,3,4,5
# ])
# print(array)

# identity_matrix=np.eye(2)
# print(identity_matrix)

# zero_array=np.zeros((2,3))
# print(zero_array)

# custom_array=np.arange(1,11,1)
# print(custom_array)

# line_space=np.linspace(1,11,2)
# print(f"line spaced array {line_space}")

# ones_array=np.ones((2,2))
# print(ones_array)

# np.random.seed(0)
# random_array=np.random.randint(0,21,size=(4,4))
# print(random_array)

# fixed_type=np.array([1,2,3],dtype=int)
# print(fixed_type)

#Array properties

# array=np.array([[1,2,3],
#                 [4,5,6],
#                 [7,8,9]]
#                 )
# print(array)
# dimension =array.ndim
# print("dimnsion",dimension )
# row,col=array.shape
# print("row and col :",row,col)
# numberOfElement=array.size
# print("Number of element :",numberOfElement)
# itemSize=array.itemsize
# print("The each element size :",itemSize)
# numberOfbytes=array.nbytes
# print(numberOfbytes)


# reshaped_array=array.reshape(1,9)
# print(reshaped_array)

# flat_array=array.flatten() return copy
# print(flat_array)

# print(array.ravel())  return view
 
# array=np.array([1,2,3,4,5])
# float_arr=array.astype(np.float64)
# print(array.dtype)
# print(float_arr.dtype)

# array=np.array([1,2,3,4,5])
# print(array*5)

# print("sum",np.sum(array))
# print("minus",np.min(array))
# print("mean",np.mean(array))
# print("SD",np.std(array))

#Indexing
# array =np.array([[1,2,3,4],[5,6,7,8]])
# print(array[1,1])
# #Slicing
# arr=np.arange(1,11,1)
# print(arr[1:5:1])
# print(arr[::-1])
# print(arr[:9])
#fancy indexing 
# arr=np.array([11,12,13,14,15,16,17,18,19])
# print(arr[[0,3,5]])
# array=np.arange(10)
# print(array[array>5])

# arr1=np.array([[1,2],[3,4]])
# arr2=np.array([[5,6],[7,8]])

# new_arr=np.concatenate((arr1,arr2),axis=1)
# print(new_arr)

# arr=np.array([1,2,3,4,5])
# print(arr)
# arr_new=np.delete(arr,2,axis=None)
# print(arr_new)
# arr_2d=np.array([[1,2,3],[4,5,6]])
# print(arr_2d)
# new_arr2d=np.delete(arr_2d,0,axis=1)
# print(new_arr2d)

#stacking and spliting

# arr1=np.array([[1,2,3,4],[5,6,7,8]])
# arr2=np.array([[10,20,30,40],[50,60,70,80]])
# print(np.hstack((arr1,arr2)))
#broadcasting and vectorization


# arr=np.array([10,20,30,40,50])
# arr=arr-(arr*10/100)
# print(arr)

# matrix=np.array([[1,2,3,4],[5,6,7,8]])
# vector=np.array([100,100,100,100])
# newVector=np.multiply(matrix,vector)
# print(newVector)
#missing values handling

# arr=np.array([1,2,3,np.nan,12])
# print(arr)
# cleaned_array=np.nan_to_num(arr,786)
# print("cleaned array of nan values are :",cleaned_array)
# arr1=np.array([1,2,3,4,np.inf,-np.inf])
# print(arr1)
# cleaned_array1=np.nan_to_num(arr1,posinf=1000,neginf=-1000)
# print("cleaned array1 of infinite numbers are :",cleaned_array1)