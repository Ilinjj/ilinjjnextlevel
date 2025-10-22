#!/usr/bin/env python3
"""
Generador de dataset sintético de cotizaciones futbolísticas.
Crea un archivo Excel con 500+ registros de cotizaciones para entrenar el modelo.
"""

import pandas as pd
import numpy as np
from pathlib import Path
import random

def generate_synthetic_football_data(n_samples: int = 600) -> pd.DataFrame:
    """
    Genera datos sintéticos de cotizaciones futbolísticas con resultados.
    
    Args:
        n_samples: Número de muestras a generar
        
    Returns:
        DataFrame con columnas ['Local', 'Empate', 'Visita', 'Resultado']
    """
    np.random.seed(42)
    random.seed(42)
    
    data = []
    
    for _ in range(n_samples):
        # Generar cuotas realistas basadas en probabilidades implícitas
        # Cuotas más bajas = mayor probabilidad de victoria
        
        # Determinar el resultado real primero (para crear cuotas coherentes)
        result = np.random.choice(['1', 'X', '2'], p=[0.45, 0.25, 0.30])
        
        if result == '1':
            # Victoria local - cuota local baja, visita alta
            local_odds = np.random.uniform(1.3, 2.2)
            draw_odds = np.random.uniform(3.0, 4.5)
            away_odds = np.random.uniform(3.5, 8.0)
        elif result == 'X':
            # Empate - cuotas medias y similares
            local_odds = np.random.uniform(2.5, 3.8)
            draw_odds = np.random.uniform(2.8, 3.6)
            away_odds = np.random.uniform(2.5, 4.0)
        else:  # result == '2'
            # Victoria visitante - cuota visita baja, local alta
            local_odds = np.random.uniform(3.5, 8.0)
            draw_odds = np.random.uniform(3.0, 4.5)
            away_odds = np.random.uniform(1.3, 2.2)
        
        # Agregar algo de ruido para hacer más realista
        local_odds += np.random.normal(0, 0.1)
        draw_odds += np.random.normal(0, 0.1)
        away_odds += np.random.normal(0, 0.1)
        
        # Asegurar que las cuotas sean >= 1.01
        local_odds = max(1.01, local_odds)
        draw_odds = max(1.01, draw_odds)
        away_odds = max(1.01, away_odds)
        
        # Redondear a 2 decimales
        local_odds = round(local_odds, 2)
        draw_odds = round(draw_odds, 2)
        away_odds = round(away_odds, 2)
        
        data.append({
            'Local': local_odds,
            'Empate': draw_odds,
            'Visita': away_odds,
            'Resultado': result
        })
    
    return pd.DataFrame(data)

def main():
    """Función principal para generar y guardar el dataset."""
    print("Generando dataset sintético de cotizaciones futbolísticas...")
    
    # Generar datos
    df = generate_synthetic_football_data(600)
    
    # Crear directorio data si no existe
    data_dir = Path(__file__).parent / "data"
    data_dir.mkdir(exist_ok=True)
    
    # Guardar en Excel
    file_path = data_dir / "cotizaciones.xlsx"
    df.to_excel(file_path, index=False, engine='openpyxl')
    
    print(f"Dataset generado exitosamente:")
    print(f"- Ubicación: {file_path}")
    print(f"- Registros: {len(df)}")
    print(f"- Columnas: {list(df.columns)}")
    print(f"- Distribución de resultados:")
    print(df['Resultado'].value_counts().sort_index())
    
    # Mostrar algunas estadísticas
    print(f"\nEstadísticas de cuotas:")
    print(df[['Local', 'Empate', 'Visita']].describe())

if __name__ == "__main__":
    main()