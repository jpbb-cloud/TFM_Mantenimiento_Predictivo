import pandas as pd
import numpy as np
from datetime import datetime, timedelta
import random

def generate_data():
    n_registros = 60
    matriculas = ['HN-120', 'HN-125', 'HN-130', 'HN-142']
    
    # Fallos reales (Para probar supervivencia y regresión)
    fallos_criticos = [
        "Fuga de líquido hidráulico en el actuador",
        "Vibración excesiva en el rotor de cola",
        "Fallo en el indicador de torque",
        "Grieta en panel estructural ATA 53",
        "Ruido anormal en la transmisión principal"
    ]
    
    # Falsos positivos (Para probar el filtrado de ATA 12)
    servicios_rutina = [
        "Repostaje de combustible JP-8",
        "Limpieza exterior y lavado de compresor",
        "Inspección visual diaria sin novedades",
        "Aprovisionamiento de aceite motor",
        "Movimiento de aeronave a hangar"
    ]

    data = []
    for mat in matriculas:
        tsn_acumulado = random.randint(100, 500)
        fecha_base = datetime(2025, 1, 1)
        
        for i in range(15):
            fecha = fecha_base + timedelta(days=i*random.randint(5, 10))
            tsn_acumulado += random.randint(5, 40)
            
            # 70% fallos reales, 30% servicios de rutina (ATA 12)
            tipo = "fallo" if random.random() > 0.3 else "servicio"
            fallo = random.choice(fallos_criticos if tipo == "fallo" else servicios_rutina)
            
            data.append([mat, fecha.strftime('%Y-%m-%d'), tsn_acumulado, fallo, "Acción correctiva realizada"])

    df = pd.DataFrame(data, columns=['MATRICULA', 'FECHA', 'TSN', 'FALLO_REPORTADO', 'SOLUCION'])
    df.sort_values(by=['MATRICULA', 'FECHA']).to_excel('prueba_dummy.xlsx', index=False)
    print("Archivo 'prueba_dummy.xlsx' generado con éxito.")

if __name__ == "__main__":
    generate_data()