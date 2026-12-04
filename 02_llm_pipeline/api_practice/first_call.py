import requests

headers = {"User-Agent": "bridge-lab-portfolio github.com/ezgioral10-max/bridge-lab-portfolio"}

r = requests.get(
    "https://api.met.no/weatherapi/locationforecast/2.0/compact",
    params={"lat": 63.43, "lon": 10.39},
    headers=headers,
    timeout=10,
)
print(r.status_code)
print("Data valid until:", r.headers["Expires"])
data = r.json()
first = data["properties"]["timeseries"][0]
print(first["time"], first["data"]["instant"]["details"]["air_temperature"], "°C in Trondheim")