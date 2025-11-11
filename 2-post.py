import requests
import json

url = "https://cwvizorapi.azurewebsites.net/detecht/process"

payload = json.dumps([
  "Kesimpta's competitors"
])
headers = {
  'Content-Type': 'application/json'
}

try:
    # Realizar la solicitud POST
    response = requests.request("POST", url, headers=headers, data=payload)

    # Verificar el estado de la respuesta
    if response.status_code == 200:
        print("POST exitoso:", response.json())
    else:
        print(f"Error en el POST: {response.status_code} - {response.text}")
except Exception as e:
    print("Ocurrió un error:", str(e))


