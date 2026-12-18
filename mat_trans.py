import numpy as np

#Create a 6 × 6 matrix containing integers from 1 to 36.
array = np.array([[1,2,3,4,5,6],
                 [7,8,9,10,11,12],
                 [13,14,15,16,17,18],
                 [19,20,21,22,23,24],
                 [25,26,27,28,29,30],
                 [31,32,33,34,35,36]])

print(array.shape)

#Extract the central 4 × 4 matrix.
array2 = array[1:5, 1:5]
print(array2)

#Extract all elements located on the main diagonal.
array3 = np.diag(array)
print(array3)

#Extract all elements located on the secondary diagonal.
array4 = np.flip(array)
print(array4)
array5 = np.diag(array4)
print(array5)

#Replace all even numbers with -1 without changing the original matrix.
array6 = np.where(array%2 != 0, array, -1)
print(array6)

#Reverse the order of rows.
array7 = np.flipud(array)
print(array7)

#Reverse the order of rows.
array8 = np.fliplr(array)
print(array8)

#Calculate the sum of each row and each column.
print(np.sum(array[0:1]))
print(np.sum(array[1:2]))
print(np.sum(array[2:3]))
print(np.sum(array[3:4]))
print(np.sum(array[4:5]))
print(np.sum(array[5:6]))

for n in range(6):
    print("Sum of", n+1, "row: ", np.sum(array[n:n+1]))

for n in range(6):
    print("Sum of", n+1, "column: ", np.sum(array[:, n:n+1]))

#Create a new matrix by swapping the first and last rows
array9 = array.copy()
array9[[0,-1]] = array[[-1,0]]
print(array9)    
