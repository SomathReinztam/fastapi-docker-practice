Para probar tu API de **FastAPI** usando la librería **requests** de Python, necesitas:

1. **Levantar el servidor FastAPI** con Uvicorn.
2. **Hacer una petición HTTP** desde un script Python usando `requests`.

Aquí tienes los pasos completos.

---

### ✅ 1. Levantar tu API de FastAPI

Guarda tu código en un archivo, por ejemplo:

`main.py`

```python
from fastapi import FastAPI  

app = FastAPI()

@app.get("/")
def read_root():
    return {"hello": "world"}
```

Luego ejecútalo con Uvicorn:

```bash
uvicorn main:app --reload
```

Esto levantará el servidor en:

```
http://127.0.0.1:8000/
```

---

### ✅ 2. Probar la API usando `requests`

Crea otro archivo Python, por ejemplo `client.py`:

```python
import requests

# URL del endpoint
url = "http://127.0.0.1:8000/"

response = requests.get(url)

print("Status code:", response.status_code)
print("Response JSON:", response.json())
```

Ejecuta:

```bash
python client.py
```

---

### 📌 Resultado esperado

Deberías ver:

```
Status code: 200
Response JSON: {'hello': 'world'}
```

---

Si quieres, también puedo mostrarte cómo probar endpoints con parámetros, POST, headers, autenticación, etc. ¿Deseas un ejemplo más avanzado?
