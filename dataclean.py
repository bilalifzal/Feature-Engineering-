import pandas as pd
import numpy as np

s=pd.read_csv('raw_data.csv')

print(s)
print(s.isnull())
print(s.isnull().sum())

print(s.dropna())

ageme=s["age"].mean()
print(ageme)
print(s.fillna(ageme))

print(s.ffill())


#Handling duplicate values
print(s.duplicated())
print(s.drop_duplicates())

#handling datatypes
