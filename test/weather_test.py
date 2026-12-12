import requests

API_KEY = "414844587b514cf093e52638250907"

city = "Hyderabad"

url = f"http://api.weatherapi.com/v1/current.json?key={API_KEY}&q={city}"

response = requests.get(url)

print(response.status_code)
print(response.json())