import numpy as np
list=[10,20,22,21,34,56,78,100]
print(list)

list_arr=np.array(list) # convert list to array
print(list_arr)
print(type(list_arr)) # display type of array 

list1=[10,52,65,78]
list2=[58,89]

two_dim=np.array([list1,list2],dtype=object)  # in list gives different type length then use dtype is object 
print(two_dim)

list1=[10,52,65,78]
list2=[58,89,96,29]

two_dim=np.array([list1,list2])
print("\n",two_dim)

list3=[52,78,98,79]

three_dim=np.array([[list1,list2,list3]])
print("\n",three_dim)

print(two_dim.ndim)
print(three_dim.ndim)


arr_1d=np.array([100,90,80,70])
print("1 D array:",arr_1d)

arr_2d=np.array(
        [
                [10,290,390],
                [45,89,85]
        ]
)

print("2 D array:",arr_2d)

py_list=[2,1,3]
print("Multiple by 2:",py_list*2)

np_arr=np.array([10,20,30])  # element wise multiplication
print("Multiplication of array:",np_arr*2) 

# numpy array attributes

arr1=np.array([
        [10,20,23],
        [52,45,85]
])
print(arr1)

print("Shape of arr",arr1.shape) # display the column and row 
print("Size of arr:",arr1.size) # total element of array
print("Dimensional of arra",arr1.ndim) # dimensional of array like 1D or 2D 
print("Data type of array:",arr1.dtype) # data type of array


# create 2 array- 1D and 2D find its attributes

arr_1d=np.array([45,10,38,68,14])

arr_2d=np.array([
        [10,20,39,00,89],
        [90,39,40,30,29]
])

print(arr_1d)
print(arr_2d)

print(arr_1d.ndim)
print(arr_1d.size)
print(arr_1d.dtype)
print(arr_1d.shape)

print(arr_2d.size)
print(arr_2d.ndim)
print(arr_2d.dtype)
print(arr_2d.shape)


# array initialization methods

# zeros array
zero_arry=np.zeros((2,3))
print(zero_arry)

zero_arr=np.zeros((1,3))
print("\n",zero_arr)

# ones array

one_arr=np.ones((2,3))
print("\n",one_arr) 

# full array

full_arr=np.full((2,3),10) # pass two parameters one is shape and values 
print("\n",full_arr)


# identity matrics (diagonal elements are 1 and other elements are 0 it is 3 by 3 matrix)

identity_matrix=np.eye(3)
print("\n",identity_matrix)

# empty array

emp_arr_1d=np.empty((4))
print("\n",emp_arr_1d) # display 4 empty values

emp_arr_2d=np.empty((2,3))
print("\n",emp_arr_2d)

# eventy space array

print(np.arange(1,20,2)) # arrange is used to print the values like start end and steps 

# specific number of eqally spaced values between a range

print(np.linspace(1,10,4))

# random values array -- by defaults it gives float values

rand_arr=np.random.rand(2,3) # pass the shape of array
print("\n",rand_arr)

# find only integer array then 

arr_randint=np.random.randint(1,10,(4,4)) # pass to values one is start and end values and another is shapes
print(arr_randint)

# array indexing and slicing

arr=np.array([20,30,99,48,39])
print(arr)

print("Find Index of 1 elements in array:",arr[1])
print("Find Index of 0 elements in array:",arr[0])
print("Find Index of 4 elements in array:",arr[4])
print("Find Index of last elements in array:",arr[-1])
print("Find Index of first elements in array:",arr[-4])


# array slicing  [start:stop:step]

arr=np.array([20,30,99,48,39])
print(arr)

print("Find first 3 elements:",arr[0:3])
print("Find last 3 elements:",arr[2:])
print("Find last 3 elements:",arr[-3:])
print("Find middle values:",arr[1:4:])

print("find jump by 2 :",arr[0:-1:2])
print("find jump by 1 :",arr[0:4:1])
print("find jump by 3 :",arr[0:4:3])


# 2D array indexing and slicing 

arr2D=np.array([
        [1,2,3],
        [4,5,6]
])
print(arr2D)

print("find first row first index of 2D array :",arr2D[0][0])
print("find first row third index of 2D array :",arr2D[0][2])
print("find first column second index of 2D array :",arr2D[1][0])
print("find second column last index of 2D array :",arr2D[1][1])
print("find first row last index of 2D array :",arr2D[0][2])

print(arr2D[1])
print(arr2D[1:]) # display 2D array 1 row

print(arr2D[0:,1]) # before comma goess to row after that column

# 3D array 

arr3D=np.array([
        [1,2,3],
        [4,5,6],
        [7,8,9]
])
print("\n",arr3D)

# indexing 
print(arr3D[2][2]) # output 9
print(arr3D[1][1]) # output  5
print(arr3D[0][2]) # output 3
print(arr3D[2][0]) # output 7
print(arr3D[0][0]) # output 1


# slicing

print(arr3D[1:]) # display 2 rows 
print(arr3D[0:]) # display all rows 
print(arr3D[1:,1]) # display 5 and 8 column 
print(arr3D[:,0]) # display first column 

# array reshaping and flattening

arr=np.array([1,2,3,4,5])
print(arr)

reshape=arr.reshape(5,1)
print(reshape)
# reshape1=arr.reshape((5,1))
# print(reshape1)

arr=np.array([1,2,3,4,5,6])
print(arr)

reshape2=arr.reshape(3,2)
print(reshape2)


print(reshape.flatten()) # flatten is used to convert 2D or multiple array into 1D array


# Array Stacking and splitting

a=np.array([1,2,3])
b=np.array([4,5,6])

print(np.vstack((a,b)))  # vertical stacking - raw wise
print(np.hstack((a,b)))  # horizontal stacking - column wise 


c=np.array([[1,2,3],[5,6,7]])
print(np.hsplit(c,3))
# another way to split
split=np.hsplit(c,3) # horizontal split

for s in split:
        print(s)
        
# vertical split

vsplit=np.vsplit(c,2) # vertical split

for s in vsplit:
        print(s)
        
        
# mathematical operation on array

a=np.array([10,52,85,95])
print(a)

print(a*2) # multiplication

print(a+2) # addition 
print(a//2) # div
print(a%2) # mod
for i in a:
        print(i*2)

b=np.array([12,30,20,10])
print(np.square(b)) # square
print(np.sqrt(b)) #  square root

print(np.sin(b)) # sin 

# Mathematical operation on multiple array

a=np.array([
        [1,2,3,4,5],[10,20,30,5,8]
        ])
b=np.array([
        [6,7,8,9,8],[25,56,80,88,9]
        ])

print(np.add(a,b))
print(np.subtract(b,a))
print(np.multiply(a,b))

print(np.dot(a,b.T)) # T is transpose the elements in column


# statistical function 

a=np.array([
        [1,5,7,8],
        [7,8,9,41]
        ])

print(np.sum(a))
print(np.mean(a))
print(np.median(a))
print(np.min(a))
print(np.max(a))
print(np.std(a))

# comparison

n=np.array([10,20,30,2])
n2=np.array([11,20,8,9])

print(n==n2) # comparison each elements

print(np.array_equal(n,n2)) # comparing complate array


# Brodcasting

a=np.array([10,20,30,40])
b=np.array([4])

print(a+b)

# pass none value in array

arr=np.array([10,20,np.nan,12,45,np.nan,9])
print(arr)

# find none values in array

print(np.isnan(arr))