from logic.DetectorCiclos import DetectorCiclos

def procesar_opcion(option):
    if option == "1":
        ruta = input("\nIngrese la ruta del archivo: ")

        detector = DetectorCiclos()
        detector.cargar_archivo(ruta)

        if detector.hay_ciclo():
            print("\nHay ciclo detectado.")
        else:
            print("\nNo hay ciclo detectado.")
    elif option == "2":
        print("\nGracias por usar el programa!")
    else:
        print("\nOpción inválida.")