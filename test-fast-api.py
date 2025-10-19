import requests

# URL base de tu API (ajústala si está en otro puerto o dominio)
BASE_URL = "http://127.0.0.1:8000"

# ID del jugador que quieres consultar
player_id = 1001

# Construir la URL del endpoint
url = f"{BASE_URL}/players/{player_id}"

# Hacer la petición GET
response = requests.get(url)

# Verificar el código de estado
if response.status_code == 200:
    player = response.json()
    print("✅ Jugador encontrado:")
    print(player)
else:
    print(f"❌ Error {response.status_code}: {response.text}")


"""

en una terminal aplicar:
uvicorn models:app --reload

en otra terminal aplicar:
test-fast-api.py


response:

✅ Jugador encontrado:
{'first_name': 'Aaron', 'last_name': 'Rodgers', 'position': 'QB', 'player_id': 1001, 'gsis_id': '00-0023459', 'last_changed_date': '2024-04-18'}

"""