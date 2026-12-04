import requests

r = requests.post(
    "https://httpbin.org/post",
    json={"participant": "P01", "answer": "I mostly use AI for emails"},
    timeout=30,
)
print(r.status_code)
print(r.json()["json"])