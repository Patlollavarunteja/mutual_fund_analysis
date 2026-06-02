import requests

url = "https://api.mfapi.in/mf/125497"

response = requests.get(url)

print("Status Code:", response.status_code)

if response.status_code == 200:
    data = response.json()
    print("Scheme Name:")
    print(data["meta"]["scheme_name"])
else:
    print("API Request Failed")