import pandas as pd
import os

# 1. Definimos la ruta dinámica hacia la carpeta data_files
# Esto obtiene la ruta absoluta de loader.py, sube un nivel (a la raíz del proyecto) y entra a data_files
DIRECTORIO_ACTUAL = os.path.dirname(os.path.abspath(__file__))
DIRECTORIO_RAIZ = os.path.dirname(DIRECTORIO_ACTUAL)
CARPETA_DATOS = os.path.join(DIRECTORIO_RAIZ, 'data_files')

def cargar_market_data():
    """
    Lee la serie de precios de mercado.
    Formato: date, open, high, low, close, volume
    """
    # Construimos la ruta exacta al archivo
    ruta_archivo = os.path.join(CARPETA_DATOS, 'market_data.csv')
    
    # Cargamos el CSV usando Pandas
    # parse_dates=['date'] convierte el texto a un objeto de fecha real
    # index_col='date' pone la fecha como el índice de la tabla para búsquedas rápidas
    df_market = pd.read_csv(ruta_archivo, parse_dates=['date'], index_col='date')
    
    # Opcional: Eliminar filas vacías si las hay
    df_market = df_market.dropna()
    
    return df_market

def cargar_macro_data():
    """
    Lee los indicadores macroeconómicos.
    Formato: date, indicator, value, frequency, country, source
    """
    # En tu imagen el archivo se llama "macro_indicators.csv" (con 's' al final)
    ruta_archivo = os.path.join(CARPETA_DATOS, 'macro_indicators.csv')
    
    # Cargamos el CSV. Aquí no seteamos la fecha como índice todavía porque 
    # puede haber múltiples indicadores en la misma fecha.
    df_macro = pd.read_csv(ruta_archivo, parse_dates=['date'])
    
    return df_macro

# Función integradora (opcional para probar rápido)
def probar_carga():
    print("Cargando Market Data...")
    mercado = cargar_market_data()
    print(mercado.head()) # Muestra las primeras 5 filas
    
    print("\nCargando Macro Data...")
    macro = cargar_macro_data()
    print(macro.head()) # Muestra las primeras 5 filas

# Este bloque hace que la prueba solo corra si ejecutas este archivo directamente
if __name__ == "__main__":
    probar_carga()