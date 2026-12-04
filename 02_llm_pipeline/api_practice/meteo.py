import requests

r = requests.get(
    "https://api.open-meteo.com/v1/forecast",
    params={"latitude": 63.43, "longitude": 10.39, "current": "temperature_2m"},
    timeout=10,
)
print(r.status_code, r.url)
data = r.json()          # JSON text -> Python dictionary
print(data["current"]["temperature_2m"], "degrees in Trondheim")