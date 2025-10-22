#!/usr/bin/env python3
"""
Predictor de Fútbol - Punto de entrada principal.

Este script proporciona un menú interactivo para:
1. Entrenar el modelo de machine learning
2. Abrir la interfaz gráfica de predicción
3. Salir del programa

Ejemplo de uso:
    python main.py
"""

import sys
import os
from pathlib import Path
import logging

# Agregar el directorio src al path para importaciones
sys.path.insert(0, os.path.join(os.path.dirname(__file__), 'src'))

# Configurar logging
logging.basicConfig(
    level=logging.INFO,
    format='%(asctime)s - %(name)s - %(levelname)s - %(message)s'
)
logger = logging.getLogger(__name__)

def clear_screen():
    """Limpia la pantalla de la consola."""
    os.system('cls' if os.name == 'nt' else 'clear')

def display_banner():
    """Muestra el banner del programa."""
    banner = """
╔══════════════════════════════════════════════════════════════╗
║                   ⚽ PREDICTOR DE FÚTBOL v1.0 ⚽              ║
║                                                              ║
║  Sistema de predicción de resultados futbolísticos usando    ║
║  machine learning y cuotas de apuestas deportivas.           ║
╚══════════════════════════════════════════════════════════════╝
"""
    print(banner)

def display_menu():
    """Muestra el menú principal."""
    menu = """
📋 MENÚ PRINCIPAL

[1] 🏃‍♂️ Entrenar modelo
    └─ Entrena un nuevo modelo con los datos disponibles

[2] 🖥️  Abrir interfaz predictora (GUI)
    └─ Lanza la interfaz gráfica para hacer predicciones

[0] ❌ Salir
    └─ Terminar el programa

Seleccione una opción (0-2): """
    
    return input(menu).strip()

def option_train_model():
    """
    Ejecuta el entrenamiento del modelo.
    
    Returns:
        True si el entrenamiento fue exitoso, False en caso contrario
    """
    print("\n" + "="*60)
    print("🏃‍♂️ ENTRENAMIENTO DEL MODELO")
    print("="*60)
    
    try:
        # Importar y ejecutar el módulo de entrenamiento
        from src.train_model import main as train_main
        
        print("Iniciando proceso de entrenamiento...")
        print("(Este proceso puede tomar algunos segundos)\n")
        
        success = train_main()
        
        if success:
            print("\n✅ ¡Entrenamiento completado exitosamente!")
            print("📁 El modelo se ha guardado en: models/modelo.joblib")
            input("\nPresione ENTER para continuar...")
            return True
        else:
            print("\n❌ Error durante el entrenamiento.")
            input("\nPresione ENTER para continuar...")
            return False
            
    except ImportError as e:
        print(f"\n❌ Error de importación: {e}")
        print("Asegúrese de que todos los módulos estén instalados.")
        input("\nPresione ENTER para continuar...")
        return False
        
    except Exception as e:
        print(f"\n❌ Error inesperado: {e}")
        input("\nPresione ENTER para continuar...")
        return False

def option_open_gui():
    """
    Abre la interfaz gráfica.
    
    Returns:
        True si la GUI se abrió correctamente, False en caso contrario
    """
    print("\n" + "="*60)
    print("🖥️  INTERFAZ GRÁFICA")
    print("="*60)
    
    try:
        # Importar y ejecutar la GUI
        from src.gui import main as gui_main
        
        print("Iniciando interfaz gráfica...")
        print("(La consola quedará temporalmente inactiva)\n")
        
        success = gui_main()
        
        if success:
            print("\n✅ Interfaz gráfica cerrada.")
            input("Presione ENTER para continuar...")
            return True
        else:
            print("\n❌ Error al abrir la interfaz gráfica.")
            input("Presione ENTER para continuar...")
            return False
            
    except ImportError as e:
        print(f"\n❌ Error de importación: {e}")
        print("Asegúrese de tener PyQt5 instalado:")
        print("  pip install PyQt5")
        input("\nPresione ENTER para continuar...")
        return False
        
    except Exception as e:
        print(f"\n❌ Error inesperado: {e}")
        input("\nPresione ENTER para continuar...")
        return False

def check_requirements():
    """
    Verifica que los requisitos básicos estén disponibles.
    
    Returns:
        True si todo está disponible, False en caso contrario
    """
    print("\n🔍 Verificando requisitos...")
    
    # Verificar que existe el dataset
    data_path = Path(__file__).parent / "data" / "cotizaciones.xlsx"
    if not data_path.exists():
        print(f"❌ No se encontró el dataset: {data_path}")
        print("   Ejecute primero: python generate_dataset.py")
        return False
    else:
        print(f"✅ Dataset encontrado: {data_path}")
    
    # Verificar que existe src/__init__.py
    init_path = Path(__file__).parent / "src" / "__init__.py"
    if not init_path.exists():
        print(f"❌ No se encontró: {init_path}")
        return False
    else:
        print(f"✅ Módulo src encontrado: {init_path}")
    
    print("✅ Todos los requisitos básicos están disponibles.\n")
    return True

def main():
    """Función principal del programa."""
    try:
        # Verificar requisitos
        if not check_requirements():
            print("\n❌ No se pueden cumplir todos los requisitos.")
            print("Por favor, revise la instalación e intente nuevamente.")
            return False
        
        # Bucle principal del menú
        while True:
            clear_screen()
            display_banner()
            
            # Mostrar estado del modelo
            model_path = Path(__file__).parent / "models" / "modelo.joblib"
            if model_path.exists():
                print(f"✅ Modelo disponible: {model_path.name}")
            else:
                print(f"⚠️  Modelo no encontrado: se requiere entrenamiento")
            print()
            
            # Obtener opción del usuario
            option = display_menu()
            
            # Procesar opción
            if option == '1':
                option_train_model()
                
            elif option == '2':
                option_open_gui()
                
            elif option == '0':
                print("\n👋 ¡Gracias por usar Predictor de Fútbol v1.0!")
                print("   Hasta la próxima ⚽\n")
                break
                
            else:
                print(f"\n❌ Opción inválida: '{option}'")
                print("Por favor, seleccione una opción válida (0-2).")
                input("Presione ENTER para continuar...")
        
        return True
        
    except KeyboardInterrupt:
        print("\n\n👋 ¡Programa interrumpido por el usuario!")
        return True
        
    except Exception as e:
        print(f"\n❌ Error crítico: {e}")
        logger.error(f"Error crítico en main: {e}")
        return False

if __name__ == "__main__":
    success = main()
    sys.exit(0 if success else 1)