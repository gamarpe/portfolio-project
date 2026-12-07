import httpx

# La URL pública de tu contenedor en SnapDeploy
BASE_URL = "https://portfolio-project-1a385.containers.snapdeploy.app"

print("Conectando con la API (puede tardar ~1 min si estaba dormida)...")

# 1. Consultar lista de jugadores (con límite de 5 registros)
respuesta = httpx.get(f"{BASE_URL}/v0/players/", params={"limit": 5}, timeout=90.0)

if respuesta.status_code == 200:
    jugadores = respuesta.json()
    print(f"\nSe obtuvieron {len(jugadores)} jugadores:\n")
    
    for j in jugadores:
        nombre = f"{j['first_name']} {j['last_name']}"
        posicion = j['position']
        # Sumar todos sus puntos fantasy registrados
        total_puntos = sum(p['fantasy_points'] for p in j['performances'])
        print(f"- {nombre} ({posicion}): {total_puntos} puntos totales en {len(j['performances'])} semanas")
else:
    print(f"Error al consultar la API: {respuesta.status_code}")
