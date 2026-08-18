import numpy as np
import requests
import pandas as pd
# Yeh ek aur API hai jo currently kaam kar rahi hai
url = "https://catfact.ninja/facts?limit=10"

response = requests.get(url)

if response.status_code == 200:
    # Is API ka asil data 'data' nam ki key ke andar hota hai
    raw_data = response.json()['data'] 
    
    df = pd.DataFrame(raw_data)
    print("Data fetch ho gaya!\n")
    print(df.head())
else:
    print(f"Error: {response.status_code}")
