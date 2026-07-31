import pandas as pd

s=pd.read_csv('raw_data.csv')
print(s)
s2=s.copy()

# s2.drop_duplicates()
# print(s2.fillna(0))
# print(s2.sort_values("income"))
s2=s2.drop_duplicates()
s2=s2.fillna(0)
s2=s2.sort_values("income")


print(s2)
s2.to_csv("sorted.csv")