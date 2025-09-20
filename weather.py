import requests
import json

url = "https://open-weather13.p.rapidapi.com/city"

querystring = {"city":"hyderabad","lang":"EN"}

headers = {
	"x-rapidapi-key": "0aba19ac2bmsh3f71516424f8006p1bc19bjsn57dcc96455e8",
	"x-rapidapi-host": "open-weather13.p.rapidapi.com"
}

response = requests.get(url, headers=headers, params=querystring)

print(response.json())
