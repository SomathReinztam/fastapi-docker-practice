import requests

# URL del endpoint
url = "http://127.0.0.1:8000/"

response = requests.get(url)

print("Status code:", response.status_code)
print("Response JSON:", response.json())