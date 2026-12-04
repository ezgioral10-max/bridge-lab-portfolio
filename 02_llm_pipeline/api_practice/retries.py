import time
import requests

RETRY_CODES = {429, 500, 502, 503, 504, 529}

def get_with_retry(url, max_tries=5, **kwargs):
    for attempt in range(max_tries):
        try:
            r = requests.get(url, timeout=10, **kwargs)
        except requests.RequestException as e:
            print(f"Network error: {e}")
        else:
            if r.ok:
                return r
            if r.status_code not in RETRY_CODES:
                r.raise_for_status()   # 4xx: stop, retrying won't help
            print(f"Got {r.status_code}, retrying")
        time.sleep(2 ** attempt)       # wait 1, 2, 4, 8... seconds
    raise RuntimeError(f"Gave up after {max_tries} tries: {url}")

start = time.time()
try:
    get_with_retry("https://httpbin.org/status/503", max_tries=4)
except RuntimeError as e:
    print(e)
print(f"Took {time.time() - start:.0f} seconds")