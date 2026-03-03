# Importamos nuestros propios módulos
from data.loader import cargar_market_data
from core.technical import evaluar_estado_tecnico
from engine.decision_maker import generar_asistencia_cognitiva
from interface.reporter import imprimir_reporte_final

def iniciar_sistema():
    print("="*60)
    print(" 🚀 INICIANDO SISTEMA DE ASISTENCIA COGNITIVA 🚀")
    print("="*60)
    print("Recordatorio: Este sistema asiste tu decisión, no ejecuta operaciones ni predice precios.\n")
    
    while True:
        print("\n" + "-"*50)
        # 1. El usuario toma el control y define qué analizar
        activo = input("Ingresá el nombre del activo a analizar (o 'salir' para terminar): ")
        
        if activo.lower() == 'salir':
            print("Apagando el asistente... ¡Buenas inversiones!")
            break
            
        horizonte = input("Ingresá tu horizonte temporal (corto_plazo / largo_plazo): ")
        riesgo = input("Ingresá tu perfil de riesgo (conservador / moderado / agresivo): ")
        
        print(f"\nProcesando información para {activo}...")
        
        try:
            # 2. Motor de Datos (Extraer)
            df_mercado = cargar_market_data()
            
            # 3. Motor Técnico (Analizar Timing)
            diagnostico_tec = evaluar_estado_tecnico(df_mercado)
            
            # 4. Motor de Síntesis / Cerebro (Generar Veredicto)
            matriz_decision = generar_asistencia_cognitiva(
                diagnostico_tecnico=diagnostico_tec, 
                horizonte=horizonte.lower(), 
                perfil_riesgo=riesgo.lower()
            )
            
            # 5. Interface (Imprimir Reporte)
            imprimir_reporte_final(matriz_decision, activo_nombre=activo)
            
        except Exception as e:
            print(f"❌ Ocurrió un error al procesar {activo}: {e}")
            print("Asegurate de que los archivos CSV tengan datos.")

if __name__ == "__main__":
    iniciar_sistema()
    
