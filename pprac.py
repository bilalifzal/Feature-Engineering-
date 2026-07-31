import pandas as pd
import numpy as np 

info={
    "name":["Bilal","Tahir","Ahsan"],
    "CGPA":[3.10,3.20,3.30]
}

df=pd.DataFrame(info)

print(df)


pp=pd.Series([1,2,3,4,5,6] , index=["bilal","qwe","weq","Weqeq","wqeqe","akdjkadjalda"])
print(pp)
s1=pd.Series([11,12,13,14])
s2=pd.Series([44,55,66,77])
print(s1+s2)