import pandas as pd

s=pd.read_csv('globalAirQuality.csv')
print(s.describe())
print(s.head())
print(s.tail())
print(s.sample())



#Selection of the data by pandas 
print(s["city"])
print(s[["aqi","country",]])
print(s.loc[0,"city"])
print(s.iloc[0:3])


# #Filtering Data By Pandas
# print(s[s["aqi"] > 100] & s[s["temperature"]<20])

# print(s[s["aqi"]>100) & (s[s["temperature"]<20])
print(s[(s["aqi"]>100) & (s["temperature"]<10)])



#data cleaning propers 