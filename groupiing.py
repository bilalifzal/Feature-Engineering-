import pandas as pd
import matplotlib.pyplot as plt
s=pd.read_csv('raw_data.csv')
s=s.drop_duplicates()
s=s.fillna(0)
s2=s.copy()
print(s.groupby("country")["income"].mean())
print(s.groupby("country")["income"].min())
print(s.groupby("country")["income"].max())
print(s.groupby("country")['income'].agg(["mean","min","max"]))
print(s["age"].hist())
print(s2.plot(kind="scatter" ,x="age" ,y="income"))
plt.show()