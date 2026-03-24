# HAndles user file (read/write)

# user_handler.py
import os
import json

USERS_FILE = "users.txt"
USER_DATA_FILE = "user_data.json"

def ensure_files_exist():
   if not os.path.exists(USERS_FILE):
      open(USERS_FILE, "w").close()
   if not os.path.exists(USER_DATA_FILE):
      with open(USER_DATA_FILE, "w") as f:
         json.dump({}, f)

def get_all_users():
   ensure_files_exist()
   with open(USERS_FILE, "r") as f:
      users = [line.strip() for line in f if line.strip()]
   return users

def add_user(name):
   ensure_files_exist()
   name = name.strip()
   users = get_all_users()
   if name not in users:
      with open(USERS_FILE, "a") as f:
         f.write(name + "\n")

def load_user_data():
   ensure_files_exist()
   with open(USER_DATA_FILE, "r") as f:
      try:
         return json.load(f)
      except json.JSONDecodeError:
         return {}

def save_user_data(user, data):
   ensure_files_exist()
   all_data = load_user_data()
   all_data[user] = data
   with open(USER_DATA_FILE, "w") as f:
      json.dump(all_data, f, indent=3)
