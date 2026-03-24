# tests/test_api.py
from api_handler import APIHandler

def test_fetch_weather_invalid_key():
   handler = APIHandler(api_key="invalid_key_123")
   res = handler.fetch_weather("NowhereLand")
   # when key invalid or city invalid we should get an error
   assert "error" in res
