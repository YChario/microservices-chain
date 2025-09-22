import requests
import sys

URL = "http://localhost:8000/api/chain"

msg = " ".join(sys.argv[1:])
r = requests.post(URL, json={"message": msg}, timeout=10)
print(r.status_code, r.json())
