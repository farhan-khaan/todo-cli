import urllib.request
import urllib.error
import json

TOKEN = "eyJhbGciOiJIUzI1NiIsInR5cCI6IkpXVCJ9.eyJzdWIiOiIxMjNlNDU2Ny1lODliLTEyZDMtYTQ1Ni00MjY2MTQxNzQwMDAiLCJleHAiOjE3NjcwMzE3NTN9.VzoTDPLV_X9XWUHikWQG8tSBhfkdJojTmglzydQTOjU"
URL = "http://localhost:8000/api/v1/tasks"

req = urllib.request.Request(URL)
req.add_header("Authorization", f"Bearer {TOKEN}")

try:
    with urllib.request.urlopen(req) as response:
        print(f"Status: {response.status}")
        print(response.read().decode())
except urllib.error.HTTPError as e:
    print(f"Error: {e.code}")
    print(e.read().decode())
except Exception as e:
    print(f"Exception: {e}")
