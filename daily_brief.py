import requests
import os
import sys
from dotenv import load_dotenv

load_dotenv()

NEWS_API_KEY = os.getenv("NEWS_API_KEY")
city = sys.argv[1] if len(sys.argv) > 1 else "Madrid"

def get_weather(city="Madrid"):
    url = f"https://api.open-meteo.com/v1/forecast?latitude=40.4168&longitude=-3.7038&current=temperature_2m,weathercode"
    response = requests.get(url)
    data = response.json()
    temp = data["current"]["temperature_2m"]
    return temp

def get_news():
    url = f"https://newsapi.org/v2/top-headlines?country=us&pageSize=1&apiKey={NEWS_API_KEY}"
    response = requests.get(url)
    data = response.json()
    headline = data["articles"][0]["title"]
    return headline

def main():
    temp = get_weather(city)
    headline = get_news()

    print(f"\n☀️ Good morning!")
    print(f"📍 {city} — {temp}°C")
    print(f"📰 {headline}\n")

main() 
