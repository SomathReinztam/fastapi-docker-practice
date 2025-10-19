from pydantic import BaseModel
from typing import List, Optional
from datetime import date

class PlayerBase(BaseModel):
    first_name: str
    last_name: str
    position: str

class Player(PlayerBase):
    player_id: int
    gsis_id: Optional[str] = None
    last_changed_date: date
