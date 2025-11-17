import cv2
from deepface import DeepFace
import os
from datetime import datetime

# Mostrar menú de bienvenida
def mostrar_menu():
    print("\n" + "="*60)
    print("║" + " "*58 + "║")
    print("║" + "  DETECTOR DE EMOCIONES Y ACTITUDES FACIALES  ".center(58) + "║")
    print("║" + " "*58 + "║")
    print("="*60)
    print("\nINSTRUCCIONES:")
    print("  - Presiona 'C' para capturar la imagen actual")
    print("  - Presiona 'Q' para salir y generar el reporte")
    print("\nCLASIFICACION DE ACTITUDES:")
    print("  [+] POSITIVA  -> Feliz")
    print("  [-] NEGATIVA  -> Triste, Enojado, Miedo, Asco")
    print("  [=] NEUTRA    -> Neutral, Sorprendido")
    print("\nLas capturas se guardaran en la carpeta 'capturas/'")
    print("El reporte se generara en 'reporte_emociones.txt'")
    print("\n" + "="*60)
    input("\nPresiona ENTER para iniciar la camara...")
    print("\nIniciando camara...\n")

emociones_es = {
    "happy": "Feliz",
    "sad": "Triste",
    "angry": "Enojado",
    "surprise": "Sorprendido",
    "fear": "Miedo",
    "disgust": "Asco",
    "neutral": "Neutral"
}

actitud_emociones = {
    "happy": "POSITIVA",
    "sad": "NEGATIVA",
    "angry": "NEGATIVA",
    "surprise": "NEUTRA",
    "fear": "NEGATIVA",
    "disgust": "NEGATIVA",
    "neutral": "NEUTRA"
}

# Crear directorio para guardar capturas si no existe
if not os.path.exists('capturas'):
    os.makedirs('capturas')

# Lista para almacenar el reporte
reporte = []

# Mostrar menú
mostrar_menu()

# Abrir webcam
cap = cv2.VideoCapture(0)

while True:
    ret, frame = cap.read()
    
    if not ret:
        break
    
    # Analizar Emociones 
    try:
        result = DeepFace.analyze(frame, actions=['emotion'], enforce_detection=False)
        emocion = result[0]['dominant_emotion']
        emocion_es = emociones_es.get(emocion, emocion)
        actitud = actitud_emociones.get(emocion, "NEUTRA")
        
        # Definir colores según actitud
        if actitud == "POSITIVA":
            color = (0, 255, 0)  # Verde
            simbolo = "[+]"
        elif actitud == "NEGATIVA":
            color = (0, 0, 255)  # Rojo
            simbolo = "[-]"
        else:
            color = (0, 255, 255)  # Amarillo
            simbolo = "[=]"
        
        # Crear banner superior
        cv2.rectangle(frame, (0, 0), (640, 140), (50, 50, 50), -1)
        
        # Mostrar información con estilo
        cv2.putText(frame, f'{simbolo} Emocion: {emocion_es}', (20, 40), 
                   cv2.FONT_HERSHEY_SIMPLEX, 0.9, (255, 255, 255), 2)
        cv2.putText(frame, f'Actitud: {actitud}', (20, 80), 
                   cv2.FONT_HERSHEY_SIMPLEX, 0.9, color, 2)
        cv2.putText(frame, f'Capturas: {len(reporte)}', (20, 120), 
                   cv2.FONT_HERSHEY_SIMPLEX, 0.7, (200, 200, 200), 2)
        
        # Instrucciones en la parte inferior
        cv2.putText(frame, 'C: Capturar | Q: Salir', (20, frame.shape[0] - 20), 
                   cv2.FONT_HERSHEY_SIMPLEX, 0.6, (255, 255, 255), 2)
        
    except Exception as e:
        print("Error analizando emociones:", e)
        cv2.putText(frame, 'No se detecta rostro', (20, 50), 
                   cv2.FONT_HERSHEY_SIMPLEX, 1, (0, 0, 255), 2)

    cv2.imshow('Detector de emociones', frame)
    
    # Guardar captura con 'c'
    key = cv2.waitKey(1) & 0xFF
    if key == ord('c'):
        try:
            result = DeepFace.analyze(frame, actions=['emotion'], enforce_detection=False)
            emocion = result[0]['dominant_emotion']
            emocion_es = emociones_es.get(emocion, emocion)
            actitud = actitud_emociones.get(emocion, "NEUTRA")
            
            # Guardar imagen
            timestamp = datetime.now().strftime("%Y%m%d_%H%M%S")
            filename = f'capturas/{timestamp}_{actitud}_{emocion_es}.jpg'
            cv2.imwrite(filename, frame)
            
            # Agregar al reporte
            reporte.append({
                'timestamp': timestamp,
                'emocion': emocion_es,
                'actitud': actitud,
                'archivo': filename
            })
            
            print(f"[*] Captura #{len(reporte)} guardada: {actitud} - {emocion_es}")
        except Exception as e:
            print("[!] Error guardando captura:", e)
    elif key == ord('q'):
        break

cap.release()
cv2.destroyAllWindows()

print("\nCerrando camara...")

# Generar reporte final
if reporte:
    print("\n" + "="*60)
    print("║" + "  REPORTE FINAL DE EMOCIONES  ".center(58) + "║")
    print("="*60)
    print(f"\nTotal de capturas: {len(reporte)}")
    
    # Contar por actitud
    positivas = sum(1 for r in reporte if r['actitud'] == 'POSITIVA')
    negativas = sum(1 for r in reporte if r['actitud'] == 'NEGATIVA')
    neutras = sum(1 for r in reporte if r['actitud'] == 'NEUTRA')
    
    # Calcular porcentajes
    total = len(reporte)
    print(f"\nDISTRIBUCION DE ACTITUDES:")
    print(f"  [+] POSITIVAS: {positivas:2d} ({positivas/total*100:5.1f}%)")
    print(f"  [-] NEGATIVAS: {negativas:2d} ({negativas/total*100:5.1f}%)")
    print(f"  [=] NEUTRAS:   {neutras:2d} ({neutras/total*100:5.1f}%)")
    
    print(f"\nDETALLE DE CAPTURAS:")
    print("-" * 60)
    for i, r in enumerate(reporte, 1):
        simbolo = "[+]" if r['actitud'] == 'POSITIVA' else "[-]" if r['actitud'] == 'NEGATIVA' else "[=]"
        print(f"{simbolo} {i:2d}. {r['timestamp']} | {r['emocion']:12s} | {r['actitud']}")
    print("-" * 60)
    
    # Guardar reporte en archivo
    with open('reporte_emociones.txt', 'w', encoding='utf-8') as f:
        f.write("="*60 + "\n")
        f.write("  REPORTE DE EMOCIONES Y ACTITUDES FACIALES\n")
        f.write("="*60 + "\n\n")
        f.write(f"Fecha: {datetime.now().strftime('%d/%m/%Y %H:%M:%S')}\n")
        f.write(f"Total de capturas: {len(reporte)}\n\n")
        f.write("DISTRIBUCION DE ACTITUDES:\n")
        f.write(f"  [+] POSITIVAS: {positivas} ({positivas/total*100:.1f}%)\n")
        f.write(f"  [-] NEGATIVAS: {negativas} ({negativas/total*100:.1f}%)\n")
        f.write(f"  [=] NEUTRAS:   {neutras} ({neutras/total*100:.1f}%)\n\n")
        f.write("DETALLE DE CAPTURAS:\n")
        f.write("-" * 60 + "\n")
        for i, r in enumerate(reporte, 1):
            f.write(f"{i:2d}. {r['timestamp']} | {r['emocion']:12s} | {r['actitud']:8s} | {r['archivo']}\n")
        f.write("-" * 60 + "\n")
    
    print(f"\n[OK] Reporte guardado en 'reporte_emociones.txt'")
    print("="*60)
else:
    print("\n[!] No se guardaron capturas durante la sesion.")
    print("="*60)