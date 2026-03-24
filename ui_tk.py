# ui_tk.py
import tkinter as tk
from tkinter import messagebox
from api_handler import APIHandler
from parser import parse_weather_json

class WeatherGUI:
   def __init__(self, master, api_key=None):
      self.api = APIHandler(api_key=api_key)
      self.master = master
      master.title("Weather App")

      self.entry = tk.Entry(master, width=30)
      self.entry.pack(pady=8)

      self.btn = tk.Button(master, text="Get Weather", command=self.get_weather)
      self.btn.pack()

      self.output = tk.Text(master, height=10, width=50)
      self.output.pack(pady=8)

   def get_weather(self):
      city = self.entry.get().strip()
      if not city:
         messagebox.showinfo("Info", "Enter a city name.")
         return
      res = self.api.fetch_weather(city)
      if "error" in res:
         messagebox.showerror("API Error", res["error"])
         return
      parsed = parse_weather_json(res["data"])
      self.output.delete("1.0", tk.END)
      text = (
         f"Location: {parsed.get('city')}\n"
         f"Temp: {parsed.get('temperature')}°\n"
         f"Condition: {parsed.get('description')}\n"
         f"Humidity: {parsed.get('humidity')}%\n"
         f"Wind: {parsed.get('wind_speed')} m/s\n"
      )
      self.output.insert(tk.END, text)

# to run:
# import tkinter as tk
# root = tk.Tk()
# gui = WeatherGUI(root, api_key="YOUR_KEY")
# root.mainloop()
