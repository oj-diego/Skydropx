"""
Este programa automatiza la obtención de información de los primeros 151 Pokémon
usando la PokeAPI y guarda los datos en una hoja de Google Sheets.
"""

# ---------- FUNCIONES DE NORMALIZACIÓN ----------
"""
Función normalize(text):
- Convierte texto a minúsculas.
- Elimina tildes y caracteres especiales.
- Útil para mantener consistencia en nombres y tipos,
  similar a usar string normalization en JavaScript.
"""

# ---------- GOOGLE SHEETS ----------
"""
Conexión con Google Sheets:
- Se usan credenciales de servicio (ServiceAccountCredentials).
- La librería gspread permite leer y escribir datos en tiempo real.
- Similar a consumir APIs de backend o usar Firebase en JS.
- Se crea la hoja con encabezados: numero_pokedex, nombre, descripcion, tipos, imagen_url.
"""

# ---------- POKEAPI ----------
"""
Consumo de PokeAPI:
- Se realizan requests a endpoints de Pokémon y especies.
- Se obtiene número, nombre, descripción, tipos y URL de la imagen oficial.
- Los tipos se traducen al español y se normalizan.
- Manejo de errores con try/except y delays con time.sleep para evitar saturar la API.
- Conceptos equivalentes a fetch/axios, promesas y try/catch en JS.
"""

# ---------- RESULTADOS ----------
"""
Resultado final:
- Una hoja de Google Sheets con los primeros 151 Pokémon.
- Datos limpios, traducidos y listos para ser usados en una Pokedex web.
- Facilita renderizado de información en frontend con React, Vanilla JS o cualquier framework.
"""
