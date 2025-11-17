from fastapi.testclient import TestClient
from main import app  # Importa tu aplicación FastAPI

# Crea un cliente de prueba
client = TestClient(app)

def test_read_root():
    """Prueba el endpoint raíz"""
    response = client.get("/")
    
    # Verificar el código de estado
    assert response.status_code == 200
    
    # Verificar los datos de la respuesta
    data = response.json()
    assert data == {"hello": "world"}
    print("✅ Prueba exitosa!")

if __name__ == "__main__":
    test_read_root()