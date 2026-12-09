import requests

url = "https://platform.openai.com/api-keys?utm_source=chatgpt.com"

response = requests.get(url, timeout=10)

if response.status_code == 200:
    data = response.json()
    print("Name:", data["name"])
    print("Email:", data["email"])
    print("City:", data["address"]["city"])
else:
    print("Request failed:", response.status_code)