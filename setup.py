#!/usr/bin/env python3
"""
Script de instalación y configuración para Predictor de Fútbol v1.0
"""

import sys
import subprocess
import os
from pathlib import Path

def install_requirements():
    """Instala las dependencias del proyecto."""
    print("📦 Instalando dependencias...")
    
    try:
        subprocess.check_call([sys.executable, "-m", "pip", "install", "-r", "requirements.txt"])
        print("✅ Dependencias instaladas correctamente")
        return True
    except subprocess.CalledProcessError as e:
        print(f"❌ Error instalando dependencias: {e}")
        return False

def create_directories():
    """Crea los directorios necesarios si no existen."""
    print("📁 Verificando directorios...")
    
    directories = ["data", "models", "logs"]
    
    for directory in directories:
        Path(directory).mkdir(exist_ok=True)
        print(f"✅ Directorio {directory} verificado")
    
    return True

def generate_dataset():
    """Genera el dataset sintético si no existe."""
    data_file = Path("data/cotizaciones.xlsx")
    
    if data_file.exists():
        print("✅ Dataset ya existe")
        return True
    
    print("📊 Generando dataset sintético...")
    
    try:
        subprocess.check_call([sys.executable, "generate_dataset.py"])
        print("✅ Dataset generado correctamente")
        return True
    except subprocess.CalledProcessError as e:
        print(f"❌ Error generando dataset: {e}")
        return False

def train_model():
    """Entrena el modelo inicial."""
    model_file = Path("models/modelo.joblib")
    
    if model_file.exists():
        print("✅ Modelo ya entrenado")
        return True
    
    print("🧠 Entrenando modelo...")
    
    try:
        subprocess.check_call([sys.executable, "src/train_model.py"])
        print("✅ Modelo entrenado correctamente")
        return True
    except subprocess.CalledProcessError as e:
        print(f"❌ Error entrenando modelo: {e}")
        return False

def main():
    """Función principal de instalación."""
    print("🚀 Predictor de Fútbol v1.0 - Instalación")
    print("=" * 50)
    
    steps = [
        ("Instalando dependencias", install_requirements),
        ("Verificando directorios", create_directories),
        ("Generando dataset", generate_dataset),
        ("Entrenando modelo", train_model),
    ]
    
    all_success = True
    
    for step_name, step_func in steps:
        print(f"\n{step_name}...")
        if not step_func():
            all_success = False
            print("⚠️  Continuando con el siguiente paso...")
    
    print("\n" + "=" * 50)
    if all_success:
        print("🎉 ¡Instalación completada exitosamente!")
        print("\nUso:")
        print("  python main.py          # Menú principal")
        print("  python src/gui.py       # Interfaz gráfica")
        print("  python test_complete.py # Verificar instalación")
    else:
        print("⚠️  Instalación completada con algunos problemas.")
        print("Revise los errores anteriores.")
    
    return all_success

if __name__ == "__main__":
    success = main()
    sys.exit(0 if success else 1)