import httpx
import pandas as pd

BASE_URL = "https://portfolio-project-1a385.containers.snapdeploy.app"

respuesta = httpx.get(f"{BASE_URL}/v0/players/",
                      params={"limit": 100}, timeout=90.0)
jugadores = respuesta.json()

# Aplanar el JSON anidado (jugador + sus semanas) en una tabla plana de Pandas
df = pd.json_normalize(
    jugadores,
    record_path=["performances"],
    meta=["player_id", "first_name", "last_name", "position"],
    meta_prefix="player_"
)

# Calcular el promedio de puntos fantasy por posición (QB, RB, WR, TE...)
resumen = df.groupby("player_position")["fantasy_points"].agg(
    ["count", "mean", "max"]).round(2)
print(resumen)
