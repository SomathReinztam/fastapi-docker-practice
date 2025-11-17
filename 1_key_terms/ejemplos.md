```python
from fastapi import FastAPI
from pydantic import BaseModel

app = FastAPI()

# Modelo para POST
class Item(BaseModel):
    name: str
    description: str = None
    price: float
    tax: float = None

# Almacenamiento en memoria (solo ejemplo)
items_db = []

# GET - Obtener todos los items
@app.get("/items/")
def get_all_items():
    return {"items": items_db}

# GET - Obtener un item específico
@app.get("/items/{item_id}")
def get_item(item_id: int):
    if item_id < len(items_db):
        return items_db[item_id]
    return {"error": "Item not found"}

# POST - Crear un nuevo item
@app.post("/items/")
def create_item(item: Item):
    items_db.append(item)
    return {"message": "Item created", "item": item}

# POST con respuesta personalizada
@app.post("/users/", status_code=201)
def create_user(name: str, email: str):
    return {"message": "User created successfully", "name": name, "email": email}

```


# Test


Aquí tienes un ejemplo claro y práctico de cómo testear tus endpoints de **FastAPI** usando la librería **`requests`** en Python.

---

### ✅ **1. Instalar requests**

Si aún no la tienes:

```bash
pip install requests
```

---

### ✅ **2. Ejemplos de pruebas usando requests**

Suponiendo que tu servidor FastAPI está corriendo en:

```
http://127.0.0.1:8000
```

---

### 🔹 **GET - Obtener todos los items**

```python
import requests

url = "http://127.0.0.1:8000/items/"
response = requests.get(url)

print(response.status_code)
print(response.json())
```

---

### 🔹 **GET - Obtener un item por ID**

```python
import requests

item_id = 0
url = f"http://127.0.0.1:8000/items/{item_id}"
response = requests.get(url)

print(response.status_code)
print(response.json())
```

---

### 🔹 **POST - Crear un nuevo item**

Como el endpoint recibe un modelo `Item`, debes enviar JSON:

```python
import requests

url = "http://127.0.0.1:8000/items/"

data = {
    "name": "Laptop",
    "description": "Laptop gamer",
    "price": 4500.0,
    "tax": 0.19
}

response = requests.post(url, json=data)

print(response.status_code)
print(response.json())
```

---

### 🔹 **POST - Crear un usuario (con parámetros en la query o form)**

Tu endpoint actual:

```python
@app.post("/users/", status_code=201)
def create_user(name: str, email: str):
```

Esto significa que FastAPI espera `name` y `email` como **query params**.

### Opción 1 — Enviar como query params

```python
import requests

url = "http://127.0.0.1:8000/users/"

params = {
    "name": "Thomas",
    "email": "thomas@example.com"
}

response = requests.post(url, params=params)

print(response.status_code)
print(response.json())
```

### Opción 2 — Enviar como `form-data` (si quieres forzarlo)

Tendrás que cambiar FastAPI (usar `Form`).
Si lo cambias:

```python
from fastapi import Form

@app.post("/users/")
def create_user(name: str = Form(...), email: str = Form(...)):
```

Entonces lo envías así:

```python
response = requests.post(url, data=params)
```

---

### 📌 Notas importantes

* `requests.post(..., json=data)` → envía JSON automáticamente.
* `requests.post(..., data=data)` → envía `application/x-www-form-urlencoded`.
* Si el servidor no está iniciado, obtendrás error de conexión.
* Puedes correr FastAPI con:

```bash
uvicorn main:app --reload
```

---

Si quieres, puedo ayudarte a automatizar estos tests o crear un archivo `test_api.py` estilo pytest.
