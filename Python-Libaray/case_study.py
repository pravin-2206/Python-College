#### Student performance analysis


import numpy as np
students=np.array(["Om","Pravin","Swaraj","Harsh","Shripad"])

print(students)

marks=np.array([[15,30,40,50,70],
               [98,90,78,45,50],
               [78,56,89,56,90],
               [58,85,98,75,50],
               [78,59,79,89,56]
               ])

# student wise avg 
stud_avg=marks.mean(axis=1)  # axis 1 means display row wise 
print(stud_avg)


# subject wise avg 
stud_avg=marks.mean(axis=0) 
print(stud_avg)


# number of student fails

fails=(marks<40).sum(axis=1)
print(fails)

# student need to supports

sup=students[stud_avg<50]
print(sup)

# highest marks

high=marks.max(axis=0)
print(high)

# lowest marks

low=marks.min(axis=0)
print(low)

# print total marks 
total_marks=marks.sum(axis=1)
print("Total marks :",total_marks)

for i in range(len(students)):
        print(students[i],total_marks[i])


marks=students[stud_avg<75]
print(marks)