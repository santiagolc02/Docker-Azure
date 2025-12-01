import requests
import json

url = "https://practica-final-2.eastus2.inference.ml.azure.com/score"
api_key = "key12345"   # <<--- reemplaza aquí

headers = {
    "Content-Type": "application/json",
    "Authorization": f"Bearer {api_key}"
}

# Si tu modelo requiere un input, ponlo aquí.
# Esto es un ejemplo. Cambia el body por lo que Azure te pide.
data = {
    "input_data": [
        {"text": "hola mundo"}
    ]
}

response = requests.post(url, headers=headers, json=data)

print("Status Code:", response.status_code)
print("Response:", response.text)
