import numpy as np
import time

size=100

py_list=list(range(size))
start=time.time()
sq_li=[x**2 for x in py_list]
end=time.time()
print(f"python list time ={end-start} seconds")


num_list=np.array(py_list)
start=time.time()
sq_ar=num_list**2
end=time.time()
print(f"numpy array time is {end-start} seconds")