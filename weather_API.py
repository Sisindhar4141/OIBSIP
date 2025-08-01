import requests
import json
import time 
import os 

api_key = os.getenv("weather_API")
if not api_key:
    print("API key not found in environment variable 'weather_API'")
    exit()

area = input("Enter the location :")

url = f"http://api.openweathermap.org/data/2.5/weather?q={area}&units=metric&appid={api_key}"
get_respose = requests.get(url)
state = get_respose.json()
if get_respose.status_code == 200:
    weather = state["weather"][0]["main"]
    temp = round(state["main"]["temp"])
    hum = round(state["main"]["humidity"])
    win = state["wind"]["speed"]
     
elif get_respose == 404:
    print("The area is Invalid...")

print("The weather is fethindg from API....")
time.sleep(2)

print(f"The weather at{area} is :{weather}")
print(f"The temperature is :{temp}°C.")
print(f"The humidity is : {hum}%")
print(f"The wind speed is: {win}m/s")

