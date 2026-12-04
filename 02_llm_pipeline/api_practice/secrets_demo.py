import os
from dotenv import load_dotenv

load_dotenv()                     # finds .env and loads it
key = os.getenv("MY_API_KEY")     # like Sys.getenv() in R
print("Key loaded:", key[:3] + "...")   # never print the whole key