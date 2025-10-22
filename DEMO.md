# 🚀 DEMO RÁPIDA - Predictor de Fútbol v1.0

## 📋 Instrucciones de uso inmediato

### 1. Verificar instalación
```bash
python test_complete.py
```

### 2. Entrenar el modelo
```bash
python src/train_model.py
```

### 3. Usar la interfaz gráfica
```bash
python src/gui.py
```

### 4. O usar el menú principal
```bash
python main.py
```

## 🎯 Ejemplo de Predicción

```python
from src.predictor import Predictor

# Crear predictor
predictor = Predictor()

# Realizar predicción
result = predictor.predict(2.10, 3.40, 3.60)

print(f"Predicción: {result['label']}")
print(f"Probabilidades: {result['probabilities']}")
```

**Resultado esperado:**
```
Predicción: 1
Probabilidades: {'1': 0.93, '2': 0.0, 'X': 0.07}
```

## 📊 Características implementadas

✅ **Estructura de carpetas completa**  
✅ **Dataset sintético de 600 registros**  
✅ **Modelo ML entrenado y guardado**  
✅ **Interfaz gráfica PyQt5**  
✅ **Validaciones y manejo de errores**  
✅ **Logging profesional**  
✅ **Documentación completa**  
✅ **Listo para empaquetar con PyInstaller**  

## 🏃‍♂️ Uso rápido

1. **Entrenar**: `python src/train_model.py`
2. **Predecir**: `python src/gui.py`
3. **Empaquetar**: `pyinstaller --onefile main.py`

¡Listo! 🎉