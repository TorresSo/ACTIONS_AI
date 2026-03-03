def imprimir_reporte_final(matriz_decision, activo_nombre="Activo Desconocido"):
    """
    Toma la matriz de decisión del motor cognitivo y la formatea
    en un reporte legible para el inversor, reduciendo el sesgo emocional.
    """
    
    # Extraemos los datos del diccionario para que sea más fácil usarlos
    precio = matriz_decision['precio_evaluado']
    horizonte = matriz_decision['horizonte_inversor']
    perfil = matriz_decision['perfil_riesgo']
    sugerencia = matriz_decision['sugerencia_cognitiva']
    fundamento = matriz_decision['fundamento_tecnico']
    riesgos = matriz_decision['riesgos_explicitos']
    
    # Armamos el diseño visual del reporte usando f-strings
    print("\n" + "="*50)
    print(f" 📊 REPORTE DE ASISTENCIA COGNITIVA: {activo_nombre.upper()}")
    print("="*50)
    
    print(f"\n⚙️  PARÁMETROS DEL USUARIO:")
    print(f"   - Horizonte Temporal : {horizonte}")
    print(f"   - Perfil de Riesgo   : {perfil}")
    print(f"   - Precio de Análisis : ${precio}")
    
    print(f"\n🧠 VEREDICTO DEL SISTEMA:")
    print(f"   >>> {sugerencia} <<<")
    
    print(f"\n📖 ESTRUCTURA DEL RAZONAMIENTO (Por qué ocurre lo que ocurre):")
    print(f"   {fundamento}")
    
    print(f"\n⚠️  RIESGOS EXPLÍCITOS A CONSIDERAR:")
    print(f"   {riesgos}")
    
    print("\n" + "="*50)
    print("Recordatorio: El sistema no ejecuta operaciones ni garantiza resultados.")
    print("La decisión final se toma activo por activo y es 100% tuya.")
    print("="*50 + "\n")


