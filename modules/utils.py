import unicodedata

TIPO_TRADUCCION = {
    "normal": "normal", "fire": "fuego", "water": "agua",
    "electric": "electrico", "grass": "planta", "ice": "hielo",
    "fighting": "lucha", "poison": "veneno", "ground": "tierra",
    "flying": "volador", "psychic": "psiquico", "bug": "bicho",
    "rock": "roca", "ghost": "fantasma", "dragon": "dragon",
    "dark": "siniestro", "steel": "acero", "fairy": "hada"
}

def normalize(text):
    """Convierte texto a minúsculas y elimina tildes."""
    if not text: return ""
    text = text.lower()
    text = ''.join(
        c for c in unicodedata.normalize('NFD', text)
        if unicodedata.category(c) != 'Mn'
    )
    return text