import numpy as np

grades = np.array([85, 90, 78, 95])
print(grades)

matrix = np.array([[1,2], [3,4]])
print(matrix)

print(grades.size)
print(grades.dtype)

print(matrix.shape)   #(2, 2): rows and columns
print(grades.ndim)    #2: number of dimensions
print(grades.size)    #4: total elements
print(grades.dtype)   #Data type of the elements

print(np.mean(grades))  #package,function,variable
print(np.median(grades))
print(np.min(grades))
print(np.max(grades))
print(np.sum(grades))
print(np.std(grades)) #Population standard deviation

print(grades[grades >= 90])  #[90, 95]

print(np.sum(grades[grades >= 80]))  # 3: count grades at least 80

result = np.where(grades >= 80, "Pass", "Fail")
print(result)
