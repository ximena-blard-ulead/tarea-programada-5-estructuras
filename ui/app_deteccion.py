from logic.DetectorCiclos import DetectorCiclos

def ejecutar_app():
    ruta = input("Ingrese la ruta del archivo: ")

    detector = DetectorCiclos()
    detector.cargar_archivo(ruta)

    if detector.hay_ciclo():
        print("Hay dependencias circulares (ciclo detectado).")
    else:
        print("No hay dependencias circulares.")