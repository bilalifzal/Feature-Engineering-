import pandas as pd

s=pd.read_csv('raw_data.csv')
print(s)

# s.columns=["Name","Age","Location","Gender","Salery",]
s=s.copy()
new_col=[col for col in s.columns if col!="id"]+["id"]
print(new_col)
print(s[new_col])