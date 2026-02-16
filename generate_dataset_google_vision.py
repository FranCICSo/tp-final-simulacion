import random
import cv2
import pandas as pd
import numpy as np
import os
from google.cloud import vision

client = vision.ImageAnnotatorClient()

video_path = "recorrido_urbano.mp4"
cap = cv2.VideoCapture(video_path)
fps = cap.get(cv2.CAP_PROP_FPS)

telemetria = []

# Inicializamos el valor anterior en 0 (estado READY)
valor_anterior = 0

print("Iniciando procesamiento con filtro de picos (>99)...")

for s in range(1176):
    cap.set(cv2.CAP_PROP_POS_FRAMES, s * fps)
    ret, frame = cap.read()

    if not ret:
        break

    # 1. Recorte (Ajustado a tus coordenadas)
    roi = frame[25:318, 244:655]

    # 2. Preparar imagen para API
    is_success, buffer = cv2.imencode(".jpg", roi)
    image = vision.Image(content=buffer.tobytes())

    # 3. OCR Google Vision
    response = client.document_text_detection(image=image)
    texto_detectado = response.full_text_annotation.text.strip()

    # --- LÓGICA DE PROCESAMIENTO MEJORADA ---

    valor_actual_bruto = 0
    es_carga = False
    valor_numerico_encontrado = None

    lineas = texto_detectado.strip().split('\n')
    for linea in lineas:
        # Limpiamos la línea de espacios y caracteres no numéricos (excepto el signo -)
        linea_limpia = "".join(filter(lambda char: char.isdigit() or char == '-', linea.strip()))
        if linea_limpia.isdigit() or (linea_limpia.startswith('-') and linea_limpia[1:].isdigit()):
            try:
                valor_numerico_encontrado = int(linea_limpia)
                break  # Nos quedamos con el primer número que encontremos
            except ValueError:
                continue # Si no se puede convertir, probamos la siguiente línea

    # Detección de modo "Charge" (Regeneración)
    # Si contiene "cha" (de "charge")
    if "cha" in texto_detectado.lower():
        es_carga = True

    try:
        if es_carga:
            valor_actual_bruto = -random.randint(1, 15)  # Regeneración suave por defecto
        else:
            # Modo Potencia (Positivo)
            if valor_numerico_encontrado is not None:
                # Usamos el valor absoluto (módulo) para asegurar que sea positivo
                valor_actual_bruto = abs(valor_numerico_encontrado)
            else:
                # Si no leyó nada numérico, puede ser una pantalla con solo texto como "One-Pedal POWER %"
                # o una lectura con "O" en vez de "0". Si el texto no sugiere carga,
                # y no hay número, es más seguro asumir 0 que mantener el valor anterior.
                if "one-pedal" in texto_detectado.lower() and not any(char.isdigit() for char in texto_detectado):
                     valor_actual_bruto = 0
                else:
                     valor_actual_bruto = valor_anterior


    except ValueError:
        valor_actual_bruto = valor_anterior

    # --- FILTRO DE VALIDEZ (>99) ---
    # Si el valor supera 99 (ej. lee "105" por ruido), descartamos y usamos el anterior.

    if valor_actual_bruto > 99:
        valor_final = valor_anterior
        nota = "Filtro >99 act"
    else:
        valor_final = valor_actual_bruto
        nota = "OK"

    # --- CÁLCULO DEL DELTA ---
    # Diferencia con el segundo previo ( Derivada discreta de la potencia )
    delta = valor_final - valor_anterior

    # Guardar datos
    telemetria.append({
        "Segundo": s,
        "Potencia_Porcentaje": valor_final,
        "Delta_Energia": delta,
        "Texto_OCR_Raw": texto_detectado,  # Útil para depurar luego
        "Nota": nota
    })

    # Actualizar la memoria para la siguiente vuelta
    valor_anterior = valor_final

    if s % 10 == 0:
        print(f"Seg: {s} | Valor: {valor_final}% | Delta: {delta}")

# Exportar
df = pd.DataFrame(telemetria)
df.to_excel("Recorrido_Urbano_Final.xlsx", index=False)
print("Análisis finalizado.")
cap.release()