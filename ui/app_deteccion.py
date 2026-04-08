from ui.menu_manager import imprimir_menu
from ui.controller import procesar_opcion

def ejecutar_app():
    opcion = 0

    while opcion != "2":
        imprimir_menu()
        opcion = input("\nSeleccione la opción:")
        procesar_opcion(opcion)