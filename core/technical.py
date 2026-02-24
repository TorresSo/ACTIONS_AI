import pandas as pd

def calcular_indicadores(df_market):
    """
    Toma el DataFrame de precios y le agrega columnas matemáticas 
    necesarias para evaluar el timing.
    """
    # Calculamos una Media Móvil Simple (SMA) de los últimos 20 días.
    # Usamos la columna 'close' del DataFrame que nos dio loader.py
    df_market['SMA_20'] = df_market['close'].rolling(window=20).mean()
    
    # Calculamos qué tan lejos está el precio de hoy de su promedio histórico
    # Fórmula: (Precio de Cierre / Media Móvil) - 1
    df_market['distancia_media'] = (df_market['close'] / df_market['SMA_20']) - 1
    
    return df_market

def evaluar_estado_tecnico(df_market):
    """
    Lee los indicadores del último día disponible y emite un veredicto 
    basado en las reglas del PROYECTO ACCION.
    """
    # Primero calculamos los indicadores
    df = calcular_indicadores(df_market)
    
    # Obtenemos la última fila de la tabla (el dato más reciente, el "hoy")
    ultimo_dato = df.iloc[-1] # iloc sirve para acceder por posición, -1 es la última fila
    precio_actual = ultimo_dato['close'] 
    distancia = ultimo_dato['distancia_media']
    
    # Árbol de decisión técnica (Los "Filtros de Timing")
    estado = "neutral"
    
    if distancia > 0.15: 
        # Si el precio está un 15% por encima de su media, subió muy de golpe.
        estado = "sobreextension"
    elif distancia < -0.10:
        # Si cayó mucho por debajo de su media, podría ser zona barata.
        estado = "zona_entrada_razonable"
    elif distancia > 0.30:
        # Si subió una barbaridad, es momento de reducir riesgo.
        estado = "posible_toma_ganancia"
    else:
        # Si está cerquita de su promedio
        estado = "zona_entrada_razonable"
        
    # El módulo devuelve un paquete estructurado (diccionario) con la foto de hoy
    diagnostico = {
        "precio_actual": precio_actual,
        "distancia_a_media": round(distancia * 100, 2), # En porcentaje #round se usa para limitar los decimales, como funicona la funcion round? #round toma un número y lo redondea al número de decimales que le indiques. En este caso, redondeamos la distancia a media a 2 decimales para que sea más legible.
        "estado_timing": estado
    }
    
    return diagnostico

# ---------------------------------------------------------
# Bloque de prueba (solo se ejecuta si corres este archivo solo)
if __name__ == "__main__":
    # Importamos el loader para probar que se conecten bien
    import sys
    import os
    # Agregamos la ruta para que encuentre la carpeta data
    sys.path.append(os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
    from data.loader import cargar_market_data
    
    print("Iniciando Motor Técnico...")
    df_prueba = cargar_market_data()
    resultado = evaluar_estado_tecnico(df_prueba)
    
    print("\n--- DIAGNÓSTICO TÉCNICO DE HOY ---")
    print(f"Precio Actual: ${resultado['precio_actual']}")
    print(f"Distancia a Media: {resultado['distancia_a_media']}%")
    print(f"Veredicto: {resultado['estado_timing'].upper()}")