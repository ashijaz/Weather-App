# api_handler.py
# Handles API calls to OpenWeather API


import os
import requests  # type: ignore

# Use 3-space indentation to match your style

class APIHandler:
   def __init__(self, api_key=None):
      # Allow api_key to be passed in, or fallback to file
      if api_key:
         self.api_key = api_key
      else:
         if os.path.exists("api_key.txt"):
            with open("api_key.txt", "r") as file:
               self.api_key = file.read().strip()
         else:
            raise ValueError("API key not found. Please set OPENWEATHER_API_KEY or create api_key.txt.")

      # Base URL for OpenWeather API
      self.base_url = "http://api.openweathermap.org/data/2.5/weather"

   def fetch_weather(self, city, units="metric"):
      params = {
         "q": city,
         "appid": self.api_key,
         "units": units
      }

      try:
         resp = requests.get(self.base_url, params=params, timeout=8)
         resp.raise_for_status()
      except requests.RequestException as e:
         return {"error": f"Network/API error: {e}"}

      try:
         data = resp.json()
      except ValueError:
         return {"error": "Invalid JSON response from API."}

      # If API returns 404 city not found, include message
      if resp.status_code != 200:
         msg = data.get("message", "Unknown API error")
         return {"error": f"API error: {msg}"}

      return {"data": data}
