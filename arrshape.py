# import numpy as np
# arr=np.array([[1,2,3],[4,5,6],[7,8,9],[10,11,12]])
# print(arr.shape, arr)

# arr2=np.reshape(arr(3,4))
# print(arr2,arr.shape)


import numpy as np
arr = np.array([[1,2,3],[4,5,6],[7,8,9],[10,11,12]])
print("Original Shape:", arr.shape)

# Sahi Syntax: pehle array ka naam, phir comma, phir nayi shape
arr2 = np.reshape(arr, (3, 4))
print("\nNew Array:\n", arr2)
print("New Shape:", arr2.shape)