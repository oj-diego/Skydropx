import gspread
from oauth2client.service_account import ServiceAccountCredentials
import time
from modules.logica import obtener_datos_pokemon
def conectar_google_sheets(json_file):
    scope = [
        "https://spreadsheets.google.com/feeds",
        "https://www.googleapis.com/auth/drive"
    ]
    creds = ServiceAccountCredentials.from_json_keyfile_name(json_file, scope)
    client = gspread.authorize(creds)
    return client.open("Pokemon Scraping").sheet1

def ejecutar_scraping():
    sheet = conectar_google_sheets("confing/credentials.json")
    # Limpiar y preparar cabeceras
    sheet.clear()
    sheet.append_row(["numero_pokedex", "nombre", "descripcion", "tipos", "imagen_url"])

    print("Iniciando extracción de Pokémon...")

    for i in range(1, 152):
        try:
            fila = obtener_datos_pokemon(i)
            sheet.append_row(fila)
            print(f"✔ {fila[1]} agregado")
            time.sleep(0.2)
        except Exception as e:
            print(f"✖ Error con Pokémon #{i}: {e}")

    print("✅ Proceso finalizado con éxito.")

if __name__ == "__main__":
    ejecutar_scraping()