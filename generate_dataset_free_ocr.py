import cv2
import pytesseract
import pandas as pd
import numpy as np

# Configuración del video
video_path = "recorrido_ripio.mp4"
cap = cv2.VideoCapture(video_path)
fps = cap.get(cv2.CAP_PROP_FPS)

telemetria = []

print("Iniciando procesamiento de 1176 segundos...")

for s in range(1176):
    # Posicionar el video en el segundo exacto
    cap.set(cv2.CAP_PROP_POS_FRAMES, s * fps)
    ret, frame = cap.read()

    if not ret:
        break

    # 1. Recorte del área de potencia/regeneración (Ajustar según tu video)
    # y1:y2, x1:x2
    roi = frame[447:612, 281:496]

    # # 2. Pre-procesamiento para OCR
    # gray = cv2.cvtColor(roi, cv2.COLOR_BGR2GRAY)
    # # Aumentamos contraste para que los números blancos resalten
    # _, thresh = cv2.threshold(gray, 200, 255, cv2.THRESH_BINARY)

    # 3. OCR con configuración para números
    # psm 6: Asume un bloque de texto uniforme
    # whitelist: Solo permite números y el signo menos para regeneración
    custom_config = r'--psm 6 -c tessedit_char_whitelist=onepdalwr%0123456789'
    valor_texto = pytesseract.image_to_string(roi, config=custom_config).strip()

    # Limpieza básica de datos
    try:
        valor_numerico = int(valor_texto)
    except ValueError:
        valor_numerico = np.nan  # Para corregir manualmente luego si falló la lectura

    telemetria.append({"Segundo": s, "Potencia_Porcentaje": valor_numerico})

# Crear el Excel final
df = pd.DataFrame(telemetria)
df.to_excel("Recorrido_Ripio_Dataset_TP.xlsx", index=False)
print("Proceso finalizado. Archivo generado.")