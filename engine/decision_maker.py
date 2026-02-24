def generar_asistencia_cognitiva(diagnostico_tecnico, horizonte="largo_plazo", perfil_riesgo="moderado"):
    """
    Actúa como asistente cognitivo. Cruza el timing técnico con el perfil
    del usuario para estructurar un razonamiento explicable.
    """
    estado_tecnico = diagnostico_tecnico['estado_timing']
    distancia = diagnostico_tecnico['distancia_a_media']
    
    # Variables iniciales del veredicto
    sugerencia_final = "INDEFINIDO"
    explicacion = ""
    riesgo_implicito = ""

    # Árbol de decisión: Cruzando Timing vs Horizonte
    if estado_tecnico == "zona_entrada_razonable":
        if horizonte == "largo_plazo":
            sugerencia_final = "ACUMULAR ESTRATEGICAMENTE"
            explicacion = "El activo no presenta sobreextensión técnica. El precio está cercano a su promedio histórico, lo que ofrece un punto de entrada racional para carteras de largo plazo."
            riesgo_implicito = "El mercado general podría arrastrar el precio a la baja si el entorno macroeconómico empeora."
        elif horizonte == "corto_plazo":
            sugerencia_final = "BUSCAR ENTRADA TACTICA"
            explicacion = "Estructura de precio estable. Ideal para buscar rebotes técnicos si el volumen acompaña."
            riesgo_implicito = "Volatilidad de corto plazo."

    elif estado_tecnico == "sobreextension":
        sugerencia_final = "ESPERAR RETROCESO (CAUTELA)"
        explicacion = f"Cuidado con el sesgo emocional (FOMO). El precio está un {distancia}% por encima de su media móvil, lo que indica un movimiento demasiado acelerado."
        riesgo_implicito = "Alto riesgo de corrección natural (toma de ganancias de otros inversores)."

    elif estado_tecnico == "posible_toma_ganancia":
        if horizonte == "corto_plazo":
            sugerencia_final = "REDUCIR EXPOSICION"
            explicacion = "El activo experimentó un rally vertical. Es un momento estadísticamente óptimo para asegurar ganancias y rotar capital de manera disciplinada."
            riesgo_implicito = "El activo podría seguir subiendo irracionalmente, pero el riesgo de caída es mayor."
        else:
            sugerencia_final = "MANTENER (HOLD)"
            explicacion = "El activo está muy extendido, pero si tu horizonte es de largo plazo y el fundamento sigue intacto, no es necesario vender, aunque NO se sugiere agregar nuevo capital aquí."
            riesgo_implicito = "Soportar una caída temporal en el portafolio por corrección técnica."

    else:
        sugerencia_final = "OBSERVAR"
        explicacion = "El activo se encuentra en una zona neutral. Esperar mayor definición de la estructura del precio."
        riesgo_implicito = "Costo de oportunidad de capital inmovilizado."

    # Armamos el paquete final integrando todo
    matriz_decision = {
        "precio_evaluado": diagnostico_tecnico['precio_actual'],
        "horizonte_inversor": horizonte.replace("_", " ").upper(),
        "perfil_riesgo": perfil_riesgo.upper(),
        "sugerencia_cognitiva": sugerencia_final,
        "fundamento_tecnico": explicacion,
        "riesgos_explicitos": riesgo_implicito
    }

    return matriz_decision


# ---------------------------------------------------------
# Bloque de prueba (solo se ejecuta si corres este archivo solo)
if __name__ == "__main__":
    import sys
    import os
    
    # Agregamos la raíz del proyecto al path para que pueda importar la carpeta core y data
    directorio_raiz = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
    sys.path.append(directorio_raiz)
    
    from data.loader import cargar_market_data
    from core.technical import evaluar_estado_tecnico

    print("1. Extrayendo datos...")
    df_mercado = cargar_market_data()
    
    print("2. Calculando timing técnico...")
    diagnostico_tec = evaluar_estado_tecnico(df_mercado)
    
    print("3. Generando Asistencia Cognitiva (Largo Plazo)...\n")
    reporte = generar_asistencia_cognitiva(diagnostico_tec, horizonte="largo_plazo")
    
    print("===== REPORTE DEL ASISTENTE =====")
    print(f"Sugerencia: {reporte['sugerencia_cognitiva']}")
    print(f"Por qué: {reporte['fundamento_tecnico']}")
    print(f"Riesgos a considerar: {reporte['riesgos_explicitos']}")