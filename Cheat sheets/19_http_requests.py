"""
TOPIC: HTTP requests
WHAT:  Calling web APIs
USE:   API testing, fetching data
NOTE:  pip install requests; needs internet (uses httpbin.org)

A request has a method, URL, headers and optional body; the response has a
status and data.
Status: 2xx success, 4xx your request is wrong, 5xx the server failed.
"""
import requests

BASE = "https://httpbin.org"

# === 1. GET ===
# Read data without changing it.
# params: added to the URL
r = requests.get(f"{BASE}/get", params={"q": "py"}, timeout=10)
print(r.status_code)                  # 200
print(r.json()["args"])               # {'q': 'py'}

# === 2. RESPONSE ===
# What you assert on in API tests: status, headers and body.
# ok, headers, text, content, url, elapsed
print(r.ok)                           # True
print(r.headers["Content-Type"])      # application/json

# === 3. POST, PUT, PATCH, DELETE ===
# POST creates, PUT replaces, PATCH partly updates, DELETE removes.
# json=: send a JSON body (data= sends a form)
r = requests.post(f"{BASE}/post", json={"a": 1}, timeout=10)
print(r.json()["json"])               # {'a': 1}
print(requests.put(f"{BASE}/put", timeout=10).status_code)        # 200
print(requests.patch(f"{BASE}/patch", timeout=10).status_code)    # 200
print(requests.delete(f"{BASE}/delete", timeout=10).status_code)  # 200

# === 4. HEADERS AND AUTH ===
# Headers carry extra info such as tokens; auth= sends a username and
# password.
r = requests.get(f"{BASE}/headers", headers={"X-Id": "7"}, timeout=10)
print(r.json()["headers"]["X-Id"])    # 7
r = requests.get(f"{BASE}/basic-auth/u/p", auth=("u", "p"), timeout=10)
print(r.status_code)                  # 200

# === 5. SESSION (keeps cookies and headers) ===
# Use for several calls to one site: log in once and reuse the connection.
with requests.Session() as session:
    session.headers.update({"Accept": "application/json"})
    print(session.get(f"{BASE}/get", timeout=10).status_code)  # 200

# === 6. ERRORS ===
# A 404 does not raise by itself; raise_for_status() makes it an error.
# raise_for_status(): error on 4xx and 5xx
try:
    requests.get(f"{BASE}/status/404", timeout=10).raise_for_status()
except requests.HTTPError as e:
    print(e.response.status_code)     # 404

# other: requests.Timeout, requests.ConnectionError

# === 7. GOTCHAS ===
# There is no timeout by default, always set one
