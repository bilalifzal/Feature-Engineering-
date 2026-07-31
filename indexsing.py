import pandas as pd 
import numpy as np 

s=pd.read_csv('Sample_Submission.csv')
s2=s.copy()
s3=s.drop_duplicates()
s3=s.head(14)
s3=s.tail(20)
s3=s.sort_values("Time_taken (min)")
s3=s.info()
s3=s.describe()
s3=s.dropna()
s3['ID']=s['ID'].str.replace('0',"")
s3['ID']=s['ID'].str.replace('x',"")
print(s3)