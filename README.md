# 🎭 Detector de Emociones y Actitudes Faciales

Sistema de reconocimiento de emociones faciales en tiempo real utilizando DeepFace y OpenCV. Clasifica las emociones detectadas en tres actitudes: **POSITIVA**, **NEGATIVA** o **NEUTRA**, y genera reportes detallados con capturas de las expresiones faciales.

## 📋 Características

- ✅ Detección de emociones en tiempo real mediante webcam
- ✅ Clasificación automática en actitudes: Positiva, Negativa o Neutra
- ✅ Captura manual de imágenes con timestamp
- ✅ Generación automática de reportes con estadísticas
- ✅ Interfaz visual intuitiva con código de colores
- ✅ Análisis de 7 emociones: Feliz, Triste, Enojado, Sorprendido, Miedo, Asco, Neutral

## 🚀 Requisitos

- Python >= 3.13
- uv (gestor de paquetes)
- Webcam funcional

## 📦 Instalación

1. Clona este repositorio:
```bash
git clone <tu-repositorio>
cd face_emotions
```

2. Las dependencias se instalarán automáticamente con `uv`:
```bash
uv run main.py
```

### Dependencias incluidas:
- `deepface>=0.0.95` - Framework de reconocimiento facial
- `opencv-python>=4.12.0.88` - Procesamiento de video e imágenes
- `tf-keras>=2.20.1` - Backend de aprendizaje automático

## 🎯 Uso

### Ejecutar la aplicación:
```bash
uv run main.py
```

### Controles:
- **C** - Capturar imagen actual
- **Q** - Salir y generar reporte

### Flujo de trabajo:
1. Al ejecutar, aparecerá un menú de bienvenida con instrucciones
2. Presiona ENTER para iniciar la cámara
3. El sistema detectará automáticamente las emociones en tiempo real
4. Presiona **C** para guardar capturas de interés
5. Presiona **Q** para salir y generar el reporte final

## 🔍 Cómo Funciona el Sistema

### 1. **Inicialización** (`mostrar_menu()`)
- Muestra el menú de bienvenida con instrucciones
- Crea la carpeta `capturas/` si no existe
- Inicializa la lista de reportes vacía
- Espera confirmación del usuario para iniciar

### 2. **Captura de Video** (`cv2.VideoCapture(0)`)
- Abre la conexión con la webcam del dispositivo
- Captura frames continuos en un bucle infinito
- Lee cada frame para procesamiento

### 3. **Análisis de Emociones** (`DeepFace.analyze()`)
El sistema utiliza DeepFace, un framework de deep learning que:
- Detecta rostros en el frame usando algoritmos de detección facial
- Extrae características faciales (puntos de referencia)
- Analiza expresiones mediante redes neuronales pre-entrenadas
- Clasifica la emoción dominante entre 7 categorías
- Retorna un diccionario con:
  - `dominant_emotion`: Emoción principal detectada
  - Confianza de cada emoción
  - Región facial detectada

**Parámetros utilizados:**
- `actions=['emotion']`: Solo analiza emociones (no edad, género, etc.)
- `enforce_detection=False`: Continúa aunque no detecte rostro claramente

### 4. **Clasificación de Actitudes**
El sistema traduce las 7 emociones a 3 actitudes principales:

```python
actitud_emociones = {
    "happy": "POSITIVA",        # Estado emocional favorable
    "sad": "NEGATIVA",          # Estado emocional desfavorable
    "angry": "NEGATIVA",        # Estado emocional hostil
    "surprise": "NEUTRA",       # Estado emocional ambiguo
    "fear": "NEGATIVA",         # Estado emocional de alerta
    "disgust": "NEGATIVA",      # Estado emocional de rechazo
    "neutral": "NEUTRA"         # Estado emocional equilibrado
}
```

### 5. **Visualización en Tiempo Real**
Para cada frame procesado:

**a) Banner superior** (`cv2.rectangle()`)
- Crea un rectángulo gris oscuro (50,50,50) de 640x140 píxeles
- Sirve como fondo para el texto informativo

**b) Textos informativos** (`cv2.putText()`)
- **Emoción**: Muestra símbolo [+][-][=] y nombre en español
  - Fuente: `HERSHEY_SIMPLEX` tamaño 0.9
  - Color: Blanco (255,255,255)
  
- **Actitud**: Con código de colores según clasificación
  - Verde (0,255,0) → POSITIVA
  - Rojo (0,0,255) → NEGATIVA
  - Amarillo (0,255,255) → NEUTRA
  
- **Contador**: Número de capturas realizadas
  - Color: Gris claro (200,200,200)

**c) Instrucciones** (parte inferior)
- Muestra controles disponibles permanentemente

### 6. **Sistema de Captura** (Tecla 'C')
Cuando se presiona 'C':

**a) Re-análisis del frame actual**
```python
result = DeepFace.analyze(frame, actions=['emotion'], enforce_detection=False)
```

**b) Generación de timestamp**
```python
timestamp = datetime.now().strftime("%Y%m%d_%H%M%S")
# Ejemplo: 20251117_143052
```

**c) Nomenclatura del archivo**
```python
filename = f'capturas/{timestamp}_{actitud}_{emocion_es}.jpg'
# Ejemplo: capturas/20251117_143052_POSITIVA_Feliz.jpg
```

**d) Guardado de imagen** (`cv2.imwrite()`)
- Guarda el frame completo en formato JPEG
- Calidad por defecto (95%)

**e) Registro en reporte**
```python
reporte.append({
    'timestamp': timestamp,
    'emocion': emocion_es,
    'actitud': actitud,
    'archivo': filename
})
```

### 7. **Generación de Reporte** (Al salir con 'Q')

**a) Cálculo de estadísticas**
```python
positivas = sum(1 for r in reporte if r['actitud'] == 'POSITIVA')
negativas = sum(1 for r in reporte if r['actitud'] == 'NEGATIVA')
neutras = sum(1 for r in reporte if r['actitud'] == 'NEUTRA')
```

**b) Cálculo de porcentajes**
```python
porcentaje = (cantidad / total) * 100
```

**c) Visualización en consola**
- Resumen con total de capturas
- Distribución por actitudes con porcentajes
- Detalle línea por línea de cada captura

**d) Guardado en archivo** (`reporte_emociones.txt`)
- Formato estructurado con separadores
- Fecha y hora de generación
- Estadísticas completas
- Lista detallada con rutas de archivos

### 8. **Liberación de Recursos**
```python
cap.release()           # Libera la webcam
cv2.destroyAllWindows() # Cierra ventanas de OpenCV
```

## 📊 Clasificación de Actitudes

| Actitud | Emociones | Símbolo | Color |
|---------|-----------|---------|-------|
| **POSITIVA** | Feliz | [+] | Verde |
| **NEGATIVA** | Triste, Enojado, Miedo, Asco | [-] | Rojo |
| **NEUTRA** | Neutral, Sorprendido | [=] | Amarillo |

## 📁 Estructura de Archivos

```
face_emotions/
├── main.py                    # Código principal
├── pyproject.toml            # Configuración de dependencias
├── README.md                 # Este archivo
├── capturas/                 # Imágenes capturadas (generado)
│   └── YYYYMMDD_HHMMSS_ACTITUD_Emocion.jpg
└── reporte_emociones.txt     # Reporte generado (creado al salir)
```

## 📄 Formato del Reporte

```
============================================================
  REPORTE DE EMOCIONES Y ACTITUDES FACIALES
============================================================

Fecha: 17/11/2025 14:30:52
Total de capturas: 5

DISTRIBUCION DE ACTITUDES:
  [+] POSITIVAS: 2 (40.0%)
  [-] NEGATIVAS: 2 (40.0%)
  [=] NEUTRAS:   1 (20.0%)

DETALLE DE CAPTURAS:
------------------------------------------------------------
 1. 20251117_143052 | Feliz        | POSITIVA | capturas/...
 2. 20251117_143105 | Triste       | NEGATIVA | capturas/...
...
```

## 🔧 Tecnologías Utilizadas

### DeepFace
- Framework de análisis facial de código abierto
- Utiliza modelos pre-entrenados de deep learning
- Basado en redes neuronales convolucionales (CNN)
- Soporta múltiples backends: TensorFlow, Keras, PyTorch
- Precisión superior al 97% en detección de emociones

### OpenCV (cv2)
- Librería de visión por computadora
- Captura y procesamiento de video en tiempo real
- Operaciones de dibujo y texto sobre imágenes
- Gestión de ventanas y eventos de teclado

### TensorFlow/Keras
- Backend de aprendizaje automático
- Ejecuta los modelos de DeepFace
- Procesamiento GPU opcional para mejor rendimiento

## 🎓 Casos de Uso

- 📚 Análisis de reacciones emocionales en presentaciones
- 🏢 Evaluación de satisfacción en entrevistas
- 🎮 Estudios de experiencia de usuario
- 🧪 Investigación en psicología y comportamiento
- 📊 Análisis de estados emocionales en terapia

## 🤝 Contribuciones

Las contribuciones son bienvenidas. Por favor:
1. Fork el proyecto
2. Crea una rama para tu feature (`git checkout -b feature/NuevaCaracteristica`)
3. Commit tus cambios (`git commit -m 'Agregar nueva característica'`)
4. Push a la rama (`git push origin feature/NuevaCaracteristica`)
5. Abre un Pull Request

## 📝 Licencia

Este proyecto está bajo la licencia MIT.

## 👨‍💻 Autor

Proyecto desarrollado para la materia de Inteligencia Artificial - Semestre 9

---

**Nota**: Este sistema requiere buena iluminación y una webcam de calidad para obtener mejores resultados en la detección de emociones.
