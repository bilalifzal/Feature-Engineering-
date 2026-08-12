import requests
import pandas as pd
url = "https://gutendex.com/books"
response = requests.get(url)
if response.status_code == 200:

    
   
    data = response.json()
    
    
    df = pd.DataFrame(data)
    
    
    print("Data fetch ho gaya!")
    print(df.head())
    print(df.info())
else:
    print(f"Error aagaya hai. Status Code: {response.status_code}")
