import requests 
import gspread
from oauth2client.service_account import ServiceAccountCredentials
import time
import unicodedata

# ---------- FUNCIONES DE NORMALIZACIÓN ----------
def normalize(text):
    """
    Convierte texto a minúsculas y elimina tildes.
    """
    text = text.lower()
    text = ''.join(
        c for c in unicodedata.normalize('NFD', text)
        if unicodedata.category(c) != 'Mn'
    )
    return text

# ---------- GOOGLE SHEETS ----------
scope = [
    "https://spreadsheets.google.com/feeds",
    "https://www.googleapis.com/auth/drive"
]

creds = ServiceAccountCredentials.from_json_keyfile_name("credentials.json", scope)
client = gspread.authorize(creds)
sheet = client.open("Pokemon Scraping").sheet1

sheet.clear()
sheet.append_row([
    "numero_pokedex",
    "nombre",
    "descripcion",
    "tipos",
    "imagen_url"
])

# ---------- POKEAPI ----------
API_URL = "https://pokeapi.co/api/v2/pokemon"
SPECIES_URL = "https://pokeapi.co/api/v2/pokemon-species"

# Diccionario para traducir tipos a español y normalizar
tipo_traduccion = {
    "normal": "normal",
    "fire": "fuego",
    "water": "agua",
    "electric": "electrico",
    "grass": "planta",
    "ice": "hielo",
    "fighting": "lucha",
    "poison": "veneno",
    "ground": "tierra",
    "flying": "volador",
    "psychic": "psiquico",
    "bug": "bicho",
    "rock": "roca",
    "ghost": "fantasma",
    "dragon": "dragon",
    "dark": "siniestro",
    "steel": "acero",
    "fairy": "hada"
}

for i in range(1, 152):
    try:
        # Requests a la API
        pokemon = requests.get(f"{API_URL}/{i}").json()
        species = requests.get(f"{SPECIES_URL}/{i}").json()

        # Número y nombre normalizado
        number = i
        name = normalize(pokemon["name"])

        # Descripción en español, sin normalización
        description = next(
            (e["flavor_text"] for e in species["flavor_text_entries"]
             if e["language"]["name"] == "es"),
            "Descripción no disponible"
        )
        description = description.replace("\n", " ").replace("\x0c", " ")

        # Tipos traducidos y normalizados
        types = "/".join(
            tipo_traduccion[t["type"]["name"]] for t in pokemon["types"]
        )

        # URL de la imagen oficial
        image = pokemon["sprites"]["other"]["official-artwork"]["front_default"] or ""

        # Guardar fila en Google Sheets
        sheet.append_row([number, name, description, types, image])
        print(f"✔ {name} agregado")
        time.sleep(0.2)

    except Exception as e:
        print(f"✖ Error con Pokémon #{i}: {e}")

print("✅ Todos los Pokémon se han agregado correctamente.")
