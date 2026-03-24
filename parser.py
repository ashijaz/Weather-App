# parse/format API JSON

# parser.py

def parse_weather_json(json_data):
   """
   Return a dict with keys: city, temperature, description, humidity, wind_speed
   """
   try:
      city = json_data.get("name")
      main = json_data["main"]
      weather_arr = json_data["weather"]
      wind = json_data.get("wind", {})
      temp = main.get("temp")
      humidity = main.get("humidity")
      description = weather_arr[0].get("description") if weather_arr else "N/A"
      wind_speed = wind.get("speed", "N/A")

      return {
         "city": city,
         "temperature": temp,
         "description": description,
         "humidity": humidity,
         "wind_speed": wind_speed
      }
   except Exception as e:
      return {"error": f"Parsing error: {e}"}
