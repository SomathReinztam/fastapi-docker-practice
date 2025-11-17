# Import FastAPI 
from fastapi import FastAPI  

# Create app instance
app = FastAPI()

# Define a route using the @app.get decorator
@app.get("/")  
def read_root():
    return {"hello": "world"}


