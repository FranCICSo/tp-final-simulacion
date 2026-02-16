import cv2

# Carga tu video
cap = cv2.VideoCapture("recorrido_urbano.mp4")
ret, frame = cap.read()

if not ret:
    print("No se pudo cargar el video. Revisa la ruta.")
else:
    print("\n--- INSTRUCCIONES ---")
    print("1. Usa el CLIC IZQUIERDO para dibujar el cuadro sobre el numero.")
    print("2. Si se abre un menu del sistema, ignoralo y vuelve a hacer clic en la ventana del video.")
    print("3. Cuando el cuadro este listo, presiona ENTER para confirmar.")
    print("4. Si quieres reintentar, presiona la tecla 'c'.")

    # selectROI con parámetros para evitar que se congele
    roi = cv2.selectROI("Selector de Telemetria", frame, fromCenter=False, showCrosshair=True)

    # Solo avanzará aquí después de presionar ENTER
    x, y, w, h = roi

    # Formato listo para copiar y pegar en tu script de los 1176 segundos
    print("\n" + "=" * 40)
    print("COPIA ESTA LINEA EN TU GENERATE_DATASET.PY:")
    print(f"roi = frame[{int(y)}:{int(y + h)}, {int(x)}:{int(x + w)}]")
    print("=" * 40)

cap.release()
cv2.destroyAllWindows()