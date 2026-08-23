import pandas as pd
import numpy as np
import matplotlib.pyplot as plt
import io

# Yeh hamara messy dataset hai
messy_csv = """Shop_Name,Contact_Number,City_Address,Email,Website_Status
"Al-Madina Sweets","+92 300 1234567","Faisalabad{, D Ground","madina@yahoo.com","Needs Website"
"Burger point","0321-9876543","FSD, Kohinoor","","No Website"
"Tariq Book Stall","3335557777","faisalabad, aminpur bazar","tariq books at gmail.com","<p>Has old site</p>"
"  Tech Solutions ","00923001122334","Lahore, Gulberg","info@tech.pk","NaN"
"Haji Tikka","","Faisalabad , Jhang Bazar","",""
"""

# CSV data ko Pandas DataFrame mein load karna
df = pd.read_csv(io.StringIO(messy_csv))

print("Original Messy Data:")
df['Shop_Name'] = df['Shop_Name'].str.strip().str.title()
df['City_Address'] = df['City_Address'].str.replace('fsd', 'Faisalabad', case=False)
df=df.fillna(0)
df['City_Address'] = df['City_Address'].str.title()
df['Website_Status'] = df['Website_Status'].fillna('Unknown').astype(str)
df['Website_Status'] = df['Website_Status'].str.replace('<[^>]*>', '', regex=True)
df['Website_Status'] = df['Website_Status'].replace([0, '0'], 'No Website')
df['Email'] = df['Email'].replace([0, '0'], 'No Email')
df['Contact_Number'] = df['Contact_Number'].replace([0, '0'], 'No Contact')
print(df)
