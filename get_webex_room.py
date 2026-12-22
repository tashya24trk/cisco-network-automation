
import os
import requests
from dotenv import load_dotenv

load_dotenv()

TOKEN = os.getenv("WEBEX_ACCESS_TOKEN")

headers = {
    "Authorization": f"Bearer {TOKEN}",
    "Content-Type": "application/json"
}

response = requests.get(
    "https://webexapis.com/v1/rooms",
    headers=headers
)

if response.status_code == 200:
    rooms = response.json().get("items", [])

    for room in rooms:
        print("Room Name:", room["title"])
        print("Room ID:", room["id"])
        print("-" * 50)
else:
    print("Error:", response.status_code)
    print(response.text)
