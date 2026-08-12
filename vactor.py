import numpy as np
arr=np.array([[1,2,3],[4,5,6]])
sq=arr**2

print(sq)
 

print(arr+903)

arr2=np.array([[3,4,5,],[6,8,9]])

print(arr+arr2)



arr3=np.array([[24,54,67],[90,45,77]])
print(np.mean(arr3))
print(np.std(arr2))
print(np.median(arr))
print(np.std(arr3))


arr4=np.array([[1,2],[3,4]])
mean=np.mean(arr4)
stddd=np.std(arr4)

normalizedform=(arr4-mean)/stddd

print(normalizedform)



arr7=np.array([[2393,48595,9283],[4839,8324,1234],[7483,3456,5646]])
print("Sum is " ,np.sum(arr7))     # 15
print(np.prod(arr7))    # 120
print(np.min(arr7))     # 1
print(np.argmin(arr7))  # 0
print(np.max(arr7))     # 5
print(np.argmax(arr7))  # 4
print(np.mean(arr7))    # 3.0
print(np.median(arr7))  # 3.0
print(np.std(arr7))     # 1.41
print(np.var(arr7)) 


#Math Other Power Functions 

print(np.square(arr7))    # [1, 4, 9, 16, 25]
print(np.sqrt(arr7))      # [1, 1.41, 1.73, 2, 2.23]
print(np.pow(arr7, 3))

#Log Functions

print(np.log(arr7))
print(np.log10(arr7))
print(np.log2(arr7))
print(np.exp(arr7))

# Power Functions 
arr = np.array([1, 2, -5, 3, 8, -4, 2, 5])
print(np.abs(arr7))     # [1 2 5 3 8 4 2 5]
print(np.sort(arr7))    # [-5 -4  1  2  2  3  5  8]
print(np.unique(arr7))
