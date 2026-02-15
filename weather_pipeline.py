import requests
import pandas as pd
from datetime import datetime

# 1. FETCH (Go to the digital market for Lagos)
city = "Lagos"
api_key = "your_api_key_here"
url = f"http://api.openweathermap.org/data/2.5/weather?q={city}&appid={api_key}"
response = requests.get(url).json()

# 2. CLEAN (Process the 'raw cassava' into 'garri')
# Convert Kelvin to Celsius
temp_c = response['main']['temp'] - 273.15 
formatted_data = {
    'Time': datetime.now().strftime('%H:%M'),
    'Area': "Lagos, NG",
    'Temp_Celsius': round(temp_c, 1),
    'Humidity': response['main']['humidity']
}

# 3. SAVE (Put it in the store room)
df = pd.DataFrame([formatted_data])
df.to_csv('lagos_weather_log.csv', mode='a', header=False, index=False)
