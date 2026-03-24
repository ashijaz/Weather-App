# program entry point

import os
from ui_console import run_console_flow

def main():
   api_key = "8b897cbf2a908eb6797b05b7f956e552"

   if not api_key:
      # Optionally read from file api_key.txt
      if os.path.exists("api_key.txt"):
         with open("api_key.txt", "r") as f:
            api_key = f.read().strip()

   print("🌦️  Weather App — Starting...")

   try:
      # Pass the api_key safely
      run_console_flow(api_key=api_key)
   except Exception as e:
      print(f"Fatal error: {e}")

if __name__ == "__main__":
   main()
