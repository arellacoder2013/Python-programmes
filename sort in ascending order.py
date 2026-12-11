import numpy as np
data_type=[('name','S15'),('class','int'),('height',float),('age','int')]
students_details=[('Milan',5,4.5,10),('Ella',7,52.3,13),('Belle',7,58.7,11),('Lily',7,40.11,12),('Mia',5,45.2,10)]

#create a structured array
students=np.array(students_details,dtype=data_type)
print("Original Array")
print(students)
print("Sort by height")
print(np.sort(students, order='height'))

print("Sort by age")
print(np.sort(students, order='age'))


print('Add the classes ')
print(np.add(students['class'], students['class']))
print('Total of students classes')
print(np.sum(students['class']))
