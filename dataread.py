import pandas as pd

s=pd.read_csv('employee_data.csv')
print(s)
print(s.head())
print(s.info())
print(s.tail())
print(s.sample())

print(s.describe())
