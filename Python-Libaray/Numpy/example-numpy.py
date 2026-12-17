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