# COsole UI layer

# ui_console.py
from user_handler import get_all_users, add_user, load_user_data, save_user_data
from api_handler import APIHandler
from parser import parse_weather_json
import os

def prompt_name():
   name = input("Enter your name: ").strip().title()
   if not name:
      print("Please enter a valid name.")
      return prompt_name()
   users = get_all_users()
   if name in users:
      print(f"👋 Welcome back, {name}!")
   else:
      print(f"✨ Hello, {name}! Nice to meet you!")
      add_user(name)
   return name

def display_weather(parsed):
   if "error" in parsed:
      print(parsed["error"])
      return
   print("\n--- Weather ---")
   print(f"Location: {parsed.get('city')}")
   print(f"Temperature: {parsed.get('temperature')}°")
   print(f"Condition: {parsed.get('description').title()}")
   print(f"Humidity: {parsed.get('humidity')}%")
   print(f"Wind Speed: {parsed.get('wind_speed')} m/s")
   print("----------------\n")

def run_console_flow(api_key=None):
   name = prompt_name()
   # load saved preferences if any
   user_data = load_user_data().get(name, {})
   preferred_units = user_data.get("units", "metric")

   api = APIHandler(api_key=api_key)

   while True:
      last = user_data.get("last_city")
      prompt = f"{name}, enter a city name"
      if last:
         prompt += f" (or press Enter to use '{last}')"
      prompt += " [or type 'exit']: "

      city = input(prompt).strip()
      if city.lower() == "exit":
         print("Goodbye!")
         break
      if not city and last:
         city = last
      if not city:
         print("Please enter a city name.")
         continue

      result = api.fetch_weather(city, units=preferred_units)
      if "error" in result:
         print(result["error"])
         continue
      parsed = parse_weather_json(result["data"])
      if "error" in parsed:
         print(parsed["error"])
         continue

      display_weather(parsed)
      # Save last city for user
      user_data["last_city"] = parsed.get("city")
      user_data["units"] = preferred_units
      save_user_data(name, user_data)

      # Ask if they want another lookup
      again = input("Check another city? (y/n): ").strip().lower()
      if again != "y":
         print("Okay — have a nice day!")
         break
