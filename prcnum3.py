import numpy as np

arr1=np.zeros((2,3))
print(arr1 ,np.shape)

arr2=np.ones((10,9))
print(arr2,np.shape)

arr3=np.full((10,10) ,100000)
print(arr3,np.shape)

arr4=np.eye(8)
print(arr4,np.shape)

arr5=np.arange(3,40,4)
print(arr5,np.shape)

arr6=np.linspace(1,200)
print(arr6,np.shape)