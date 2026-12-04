import requests

for code in [404, 429, 200]:
    r = requests.get(f"https://httpbin.org/status/{code}", timeout=10)
    print(r.status_code, r.ok)


r = requests.get("https://api.github.com/users/ezgioral10-max", timeout=10)
print(r.json().keys())      # every field name in the body
print(dict(r.headers))      # every header GitHub sent back



for i in range(3):
    r = requests.get("https://api.github.com/users/ezgioral10-max", timeout=10)
    print(r.json()["public_repos"], "repos | calls left:", r.headers["X-RateLimit-Remaining"])