# Pokémon Scraping - Google Sheets
Proyecto de scraping automatizado que extrae información de los primeros 151 Pokémon desde la PokeAPI y los almacena en Google Sheets.

# Descripción
Este programa conecta con la PokeAPI para obtener datos completos de cada Pokémon (nombre, descripción, tipos, imagen) y los exporta automáticamente a una hoja de cálculo de Google Sheets. Los datos se limpian, normalizan y traducen al español.

# Características
✅ Extracción automatizada de 151 Pokémon
✅ Integración directa con Google Sheets
✅ Traducción de tipos al español
✅ Normalización de texto (sin tildes, minúsculas)
✅ Manejo de errores y delays para no saturar la API
✅ Imágenes oficiales de alta calidad
# Requisitos
Python 3.7+
Cuenta de Google con acceso a Google Sheets
Credenciales de API de Google (Service Account)
# Instalación
Clonar el repositorio
bash
git clone <url-del-repositorio>
cd DIO-Python
Crear entorno virtual
bash
python -m venv venv
source venv/bin/activate  # En Windows: venv\Scripts\activate
Instalar dependencias
bash
pip install -r requirements.txt
```

4. **Configurar credenciales de Google**
   - Crear un proyecto en [Google Cloud Console](https://console.cloud.google.com/)
   - Habilitar Google Sheets API y Google Drive API
   - Crear una cuenta de servicio y descargar el archivo JSON
   - Renombrar el archivo a `credentials.json`
   - Colocar en la carpeta `confing/` (nota: hay un typo en el código, debería ser `config/`)

5. **Crear la hoja de Google Sheets**
   - Crear una hoja llamada exactamente "Pokemon Scraping"
   - Compartir la hoja con el email de la cuenta de servicio (visible en credentials.json)

## 📁 Estructura del Proyecto
```
DIO-Python/
├── confing/
│   └── credentials.json      # Credenciales de Google (no incluido en git)
├── modules/
│   ├── logica.py            # Lógica de extracción de datos
│   └── utils.py             # Funciones auxiliares
├── main.py                  # Script principal
├── requirements.txt         # Dependencias
├── .gitignore              # Archivos excluidos de git
└── README.md               # Este archivo
🎮 Uso
Ejecutar el script principal:

bash
python main.py
```

El programa:
1. Limpia la hoja de Google Sheets
2. Agrega los encabezados
3. Extrae datos de Pokémon #1 al #151
4. Muestra progreso en consola
5. Guarda automáticamente en Google Sheets

## 📊 Estructura de Datos

La hoja de Google Sheets contiene las siguientes columnas:

| Campo | Descripción | Ejemplo |
|-------|-------------|---------|
| numero_pokedex | Número del Pokémon | 25 |
| nombre | Nombre normalizado | pikachu |
| descripcion | Descripción en español | Cuando varios de estos... |
| tipos | Tipos traducidos | electrico |
| imagen_url | URL de imagen oficial | https://raw.githubusercontent... |

##  Módulos

### `main.py`
- Conexión con Google Sheets
- Ejecución del scraping
- Manejo del flujo principal

### `modules/logica.py`
- Consumo de PokeAPI
- Procesamiento de datos
- Formateo de información

### `modules/utils.py`
- Normalización de texto
- Diccionario de traducción de tipos
- Funciones auxiliares

##  Notas Importantes

- **Typo en carpeta**: El código usa `confing/` en lugar de `config/`
- **Rate limiting**: El script incluye un delay de 0.2 segundos entre peticiones
- **Credenciales**: Nunca subir `credentials.json` a repositorios públicos
- **Permisos**: La cuenta de servicio debe tener acceso de edición a la hoja

##  Solución de Problemas

**Error de autenticación:**
```
Verificar que credentials.json esté en confing/ y tenga el formato correcto
```

**Error "Spreadsheet not found":**
```
Verificar que la hoja se llame exactamente "Pokemon Scraping" y esté compartida con la cuenta de servicio
```

**Error de API:**
```
Revisar conexión a internet y que PokeAPI esté disponible


# --------------------- DETALLE -------------------

"""
Este programa automatiza la obtención de información de los primeros 151 Pokémon
usando la PokeAPI y guarda los datos en una hoja de Google Sheets.
"""

# ---------- FUNCIONES DE NORMALIZACIÓN ----------
"""
Función normalize(text):
- Convierte texto a minúsculas.
- Elimina tildes y caracteres especiales.
"""

# ---------- GOOGLE SHEETS ----------
"""
Conexión con Google Sheets:
- Se usan credenciales de servicio (ServiceAccountCredentials).
- La librería gspread permite leer y escribir datos en tiempo real.
- Se crea la hoja con encabezados: numero_pokedex, nombre, descripcion, tipos, imagen_url.
"""

# ---------- POKEAPI ----------
"""
Consumo de PokeAPI:
- Se realizan requests a endpoints de Pokémon y especies.
- Se obtiene número, nombre, descripción, tipos y URL de la imagen oficial.
- Los tipos se traducen al español y se normalizan.
- Manejo de errores con try/except y delays con time.sleep para evitar saturar la API.
"""

# ---------- RESULTADOS ----------
"""
Resultado final:
- Una hoja de Google Sheets con los primeros 151 Pokémon.
- Datos limpios, traducidos y listos para ser usados.
"""

