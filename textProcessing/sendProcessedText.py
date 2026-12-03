import json


# backend API: http://localhost:3000/internal/api/v1/reader/texts/publication

json_file = "exampleTexts/text_output.json"

import requests

url = "http://localhost:3000/internal/api/v1/reader/texts/publication"  # Replace with your API endpoint

with open(json_file, "r", encoding="utf-8") as file:
    payload = json.load(file)

response = requests.post(url, json=payload)
print(response.status_code)
print(response.json())