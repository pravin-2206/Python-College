import numpy as np
# print(np.__version__) # find version of numpy

list1=[1,2,3,4]
print(list1)

# convert list in array

list_arr=np.array(list1)
print(list_arr)

print(type(list_arr))

arr=np.array([10,20,30,40,50])
print(arr)

print("\n2D array\n")
arr=np.array([[19,20,30,20,10],[10,30,45,25,49]]) # 2D array
print(arr)

print("\nConvert list to 2D array")

list1=[45,58,96,78]
list2=[12,56,98,74]

print(list1,list2)

arr2=np.array([list1,list2])
print(arr2)


print("\nConvert list to 3D array")

list1=[45,58,96,78]
list2=[12,56,98,74]
list3=[22,56,48,794]

print(list1,list2,list3)

print()
arr3=np.array([list1,list2,list3])
print(arr3)

print(arr3.ndim) # find how many diamensional array
print(arr2.ndim)