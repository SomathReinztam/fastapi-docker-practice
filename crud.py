from typing import List, Optional
from database import get_db_connection
from schemas import Player

def get_player(player_id: int) -> Optional[Player]:
    conn = get_db_connection()
    cursor = conn.cursor()
    cursor.execute("SELECT * FROM player WHERE player_id = ?", (player_id,))
    row = cursor.fetchone()
    conn.close()
    return Player(**dict(row)) if row else None

