Los decoradores `@app.get` y `@app.post` en FastAPI se utilizan para definir rutas y especificar el método HTTP que manejarán. Te explico cada uno:

## `@app.get` - Para solicitudes GET

Se usa para **obtener** datos del servidor. Es de solo lectura y no debería modificar datos.

```python
from fastapi import FastAPI

app = FastAPI()

# Ejemplos de @app.get
@app.get("/")
def read_root():
    return {"message": "Hello World"}

@app.get("/users/{user_id}")
def get_user(user_id: int):
    return {"user_id": user_id, "name": "John Doe"}

@app.get("/items/")
def get_items(skip: int = 0, limit: int = 10):
    return {"skip": skip, "limit": limit}
```

**Características de GET:**
- Solo para leer datos
- Los parámetros van en la URL
- Puede ser cacheado
- Permite parámetros de query

## `@app.post` - Para solicitudes POST

Se usa para **enviar** datos al servidor, generalmente para crear nuevos recursos.

```python
from fastapi import FastAPI
from pydantic import BaseModel

app = FastAPI()

# Modelo de datos para POST
class User(BaseModel):
    name: str
    email: str
    age: int

# Ejemplos de @app.post
@app.post("/users/")
def create_user(user: User):
    return {"message": "User created", "user": user}

@app.post("/items/")
def create_item(name: str, price: float):
    return {"name": name, "price": price}
```

**Características de POST:**
- Para crear nuevos recursos
- Los datos van en el cuerpo de la solicitud
- No es cacheable
- Puede tener efectos secundarios

## Ejemplo completo mostrando ambos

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

## Diferencia clave en el uso

```python
import requests

# Probando GET
response_get = requests.get("http://localhost:8000/items/")
print(response_get.json())  # Obtiene datos

# Probando POST
data = {
    "name": "Laptop",
    "price": 999.99,
    "description": "Gaming laptop"
}
response_post = requests.post("http://localhost:8000/items/", json=data)
print(response_post.json())  # Crea nuevo item
```

## Otros métodos HTTP comunes

FastAPI también soporta otros métodos:

```python
@app.put("/items/{item_id}")      # Actualizar completamente
@app.patch("/items/{item_id}")    # Actualizar parcialmente
@app.delete("/items/{item_id}")   # Eliminar
@app.options("/items/")           # Opciones
@app.head("/items/")              # Solo headers
```

## Resumen

- **`@app.get`**: Para **leer** datos (SELECT en bases de datos)
- **`@app.post`**: Para **crear** nuevos recursos (INSERT en bases de datos)
- **`@app.put`**: Para **actualizar** recursos completos (UPDATE)
- **`@app.delete`**: Para **eliminar** recursos (DELETE)

Cada método tiene un propósito específico según las convenciones RESTful APIs.