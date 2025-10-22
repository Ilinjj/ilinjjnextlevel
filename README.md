# ⚽ Predictor de Fútbol v1.0

Sistema profesional de predicción de resultados futbolísticos usando machine learning y cuotas de apuestas deportivas.

## 📋 Características

- 🧠 **Modelo ML avanzado**: RandomForestClassifier con balanceo de clases
- 🎯 **Predicciones precisas**: Predice resultados (1, X, 2) con probabilidades
- 🖥️ **Interfaz gráfica intuitiva**: PyQt5 con validaciones y mensajes claros
- 📊 **Evaluación completa**: Métricas de accuracy, F1-score y log-loss
- 💾 **Persistencia de modelos**: Guarda y carga modelos entrenados
- 📝 **Logging profesional**: Registro detallado de operaciones
- 🏗️ **Arquitectura modular**: Código organizado y mantenible

## 🚀 Instalación

### Requisitos previos
- Python 3.9 o superior
- pip (gestor de paquetes de Python)

### Pasos de instalación

1. **Clonar o descargar el proyecto**
   ```bash
   # Si descargó como ZIP, descomprima en un directorio
   cd proyecto_futbol
   ```

2. **Crear entorno virtual (recomendado)**
   ```bash
   # Windows
   python -m venv venv
   venv\Scripts\activate

   # Linux/macOS
   python3 -m venv venv
   source venv/bin/activate
   ```

3. **Instalar dependencias**
   ```bash
   pip install -r requirements.txt
   ```

4. **Verificar instalación**
   ```bash
   python main.py
   ```

## 📁 Estructura del Proyecto

```
proyecto_futbol/
├── data/
│   └── cotizaciones.xlsx          # Dataset de entrenamiento (600 registros)
├── models/
│   └── modelo.joblib              # Modelo entrenado (se genera al entrenar)
├── logs/
│   ├── training.log               # Log del entrenamiento
│   └── confusion_matrix.png       # Matriz de confusión del modelo
├── src/
│   ├── __init__.py                # Configuración del paquete
│   ├── train_model.py             # Módulo de entrenamiento
│   ├── predictor.py               # Clase Predictor
│   └── gui.py                     # Interfaz gráfica PyQt5
├── main.py                        # Punto de entrada principal
├── generate_dataset.py            # Generador de datos sintéticos
├── requirements.txt               # Dependencias con versiones fijas
└── README.md                      # Este archivo
```

## 🎯 Uso del Programa

### Opción 1: Menú interactivo

Ejecute el programa principal:
```bash
python main.py
```

Seleccione una opción:
- **[1] Entrenar modelo**: Entrena un nuevo modelo con los datos disponibles
- **[2] Abrir interfaz predictora**: Lanza la GUI para hacer predicciones
- **[0] Salir**: Termina el programa

### Opción 2: Ejecución directa

**Entrenar modelo directamente:**
```bash
python src/train_model.py
```

**Abrir interfaz gráfica directamente:**
```bash
python src/gui.py
```

### Uso de la Interfaz Gráfica

1. Ingrese las cuotas en los campos correspondientes:
   - Victoria Local (1): Ej. 2.10
   - Empate (X): Ej. 3.40
   - Victoria Visitante (2): Ej. 3.60

2. Haga clic en **"Predecir Resultado"**

3. Observe la predicción y probabilidades en el área de resultados

## 📊 Ejemplo de Uso

```
Input: Cuotas Local=2.10, Empate=3.40, Visita=3.60

Output:
🎯 PREDICCIÓN: Victoria Local (1)

📈 PROBABILIDADES ESTIMADAS:
   Victoria Local (1):  58.2%
   Empate (X):          24.1%
   Victoria Visitante (2): 17.7%
```

## 🧠 Modelo de Machine Learning

### Características del Modelo
- **Algoritmo**: RandomForestClassifier
- **Estimadores**: 300 árboles de decisión
- **Balanceo**: class_weight='balanced'
- **Preprocesamiento**: StandardScaler
- **Validación**: Stratified train/test split (80/20)

### Métricas de Rendimiento (ejemplo)
- **Accuracy**: 0.85+
- **F1-Score (macro)**: 0.83+
- **Log-Loss**: 0.45-

## 📦 Empaquetado a Ejecutable

### Usando PyInstaller

1. **Instalar PyInstaller**:
   ```bash
   pip install pyinstaller
   ```

2. **Crear ejecutable**:
   ```bash
   # Windows
   pyinstaller --onefile --windowed main.py

   # Linux/macOS
   pyinstaller --onefile main.py
   ```

3. **El ejecutable se creará en**:
   ```
   dist/main.exe    # Windows
   dist/main        # Linux/macOS
   ```

### Opciones de PyInstaller
- `--onefile`: Crea un solo archivo ejecutable
- `--windowed`: Sin consola (solo para GUI)
- `--icon=icon.ico`: Agregar icono personalizado

## 🔧 Solución de Problemas

### Error: "No se encontró el modelo"
```bash
# Entrene el modelo primero
python main.py
# Seleccione opción 1
```

### Error: PyQt5 no instalado
```bash
pip install PyQt5==5.15.10
```

### Error: Dependencias faltantes
```bash
# Reinstalar todas las dependencias
pip install -r requirements.txt --force-reinstall
```

### Error: "No module named src"
```bash
# Asegúrese de ejecutar desde el directorio principal
cd proyecto_futbol
python main.py
```

## 📝 Notas Técnicas

### Validaciones Implementadas
- ✅ Cuotas mínimas: 1.01
- ✅ Validación de tipos de datos
- ✅ Prevención de valores NaN o infinitos
- ✅ Validación de rango de cuotas (máx. 1000)

### Logging
- **Archivo**: `logs/training.log`
- **Nivel**: INFO
- **Formato**: timestamp - logger - level - message

### Seguridad
- Rutas relativas resueltas con `Path(__file__).resolve()`
- Sin hardcodeo de rutas absolutas
- Validación exhaustiva de entradas de usuario

## 🤝 Contribuciones

Para contribuir al proyecto:

1. Fork el repositorio
2. Cree una rama para su feature (`git checkout -b feature/AmazingFeature`)
3. Commit sus cambios (`git commit -m 'Add some AmazingFeature'`)
4. Push a la rama (`git push origin feature/AmazingFeature`)
5. Abra un Pull Request

## 📄 Licencia

Este proyecto está licenciado bajo la Licencia MIT - ver el archivo LICENSE para detalles.

## 👥 Autores

- **Proyecto Fútbol v1.0** - Desarrollo inicial

## 🙏 Agradecimientos

- Scikit-learn por el excelente framework de ML
- PyQt5 por la robusta interfaz gráfica
- Comunidad Python por las herramientas open source

---

**⚽ ¡Disfrute haciendo sus predicciones futbolísticas! 🎯**