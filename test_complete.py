#!/usr/bin/env python3
"""
Script de prueba completo para verificar que todo el sistema funciona.
"""

import sys
import os
from pathlib import Path

# Agregar src al path
sys.path.insert(0, os.path.join(os.path.dirname(__file__), 'src'))

def test_imports():
    """Prueba que todos los módulos se puedan importar."""
    print("🔍 Probando importaciones...")
    
    try:
        from src.predictor import Predictor
        print("✅ Predictor importado correctamente")
        
        from src.train_model import load_and_clean_data, create_pipeline
        print("✅ Módulos de entrenamiento importados correctamente")
        
        return True
        
    except Exception as e:
        print(f"❌ Error en importaciones: {e}")
        return False

def test_predictor():
    """Prueba el predictor con datos de ejemplo."""
    print("\n🧪 Probando predictor...")
    
    try:
        from src.predictor import Predictor
        
        # Crear predictor
        predictor = Predictor()
        print("✅ Predictor creado exitosamente")
        
        # Hacer predicción de prueba
        result = predictor.predict(2.10, 3.40, 3.60)
        print(f"✅ Predicción realizada: {result['label']}")
        print(f"✅ Probabilidades: {result['probabilities']}")
        
        return True
        
    except Exception as e:
        print(f"❌ Error en predictor: {e}")
        return False

def test_data_loading():
    """Prueba la carga de datos."""
    print("\n📊 Probando carga de datos...")
    
    try:
        from src.train_model import load_and_clean_data
        
        data_path = Path(__file__).parent / "data" / "cotizaciones.xlsx"
        df = load_and_clean_data(data_path)
        print(f"✅ Datos cargados: {len(df)} registros")
        print(f"✅ Columnas: {list(df.columns)}")
        
        return True
        
    except Exception as e:
        print(f"❌ Error en carga de datos: {e}")
        return False

def main():
    """Ejecuta todas las pruebas."""
    print("🚀 Iniciando pruebas del sistema Predictor de Fútbol\n")
    
    tests = [
        ("Importaciones", test_imports),
        ("Carga de datos", test_data_loading),
        ("Predictor", test_predictor),
    ]
    
    results = []
    
    for test_name, test_func in tests:
        try:
            result = test_func()
            results.append((test_name, result))
        except Exception as e:
            print(f"❌ Error en {test_name}: {e}")
            results.append((test_name, False))
    
    # Resumen
    print("\n" + "="*50)
    print("📋 RESUMEN DE PRUEBAS")
    print("="*50)
    
    all_passed = True
    for test_name, passed in results:
        status = "✅ PASÓ" if passed else "❌ FALLÓ"
        print(f"{test_name:15} {status}")
        if not passed:
            all_passed = False
    
    print("="*50)
    if all_passed:
        print("🎉 ¡TODAS LAS PRUEBAS PASARON!")
        print("\nEl sistema está listo para usar.")
        print("Ejecute: python main.py")
    else:
        print("⚠️  Algunas pruebas fallaron.")
        print("Revise los errores anteriores.")
    
    return all_passed

if __name__ == "__main__":
    success = main()
    sys.exit(0 if success else 1)