import requests
from modules.utils import normalize, TIPO_TRADUCCION
API_URL = "https://pokeapi.co/api/v2/pokemon"
SPECIES_URL = "https://pokeapi.co/api/v2/pokemon-species"

def obtener_datos_pokemon(id_pokemon):
    """Obtiene y procesa la información de un Pokémon por su ID."""
    pokemon = requests.get(f"{API_URL}/{id_pokemon}").json()
    species = requests.get(f"{SPECIES_URL}/{id_pokemon}").json()

    # Procesar nombre
    name = normalize(pokemon["name"])

    # Procesar descripción
    description = next(
        (e["flavor_text"] for e in species["flavor_text_entries"]
         if e["language"]["name"] == "es"),
        "Descripción no disponible"
    )
    description = description.replace("\n", " ").replace("\x0c", " ")

    # Procesar tipos
    types = "/".join(
        TIPO_TRADUCCION.get(t["type"]["name"], t["type"]["name"]) 
        for t in pokemon["types"]
    )

    # Procesar imagen
    image = pokemon["sprites"]["other"]["official-artwork"]["front_default"] or ""

    return [id_pokemon, name, description, types, image]