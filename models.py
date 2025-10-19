from fastapi import FastAPI, HTTPException
import crud, schemas

app = FastAPI(title="API de Estadísticas de Fantasy Football")

@app.get("/players/{player_id}", response_model=schemas.Player, tags=["Players"])
def read_player(player_id: int):
    db_player = crud.get_player(player_id=player_id)
    if db_player is None:
        raise HTTPException(status_code=404, detail="Player not found")
    return db_player

