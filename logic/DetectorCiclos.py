class DetectorCiclos:
    
    def __init__(self):
        self.grafo = {}

    def agregar_mapeo(self, pantalla_origen, campo_origen, pantalla_destino, campo_destino):
        origen = f"{pantalla_origen.strip()}.{campo_origen.strip()}"
        destino = f"{pantalla_destino.strip()}.{campo_destino.strip()}"

        if origen not in self.grafo:
            self.grafo[origen] = []

        self.grafo[origen].append(destino)

    def cargar_archivo(self, ruta):
        with open(ruta, 'r', encoding='utf-8') as archivo:
            for linea in archivo:
                if linea.strip() == "":
                    continue

                partes = linea.strip().split(",")

                if len(partes) != 4:
                    raise ValueError(f"Línea inválida: {linea}")

                self.agregar_mapeo(
                    partes[0],
                    partes[1],
                    partes[2],
                    partes[3]
                )

    def hay_ciclo(self):
        estado = {} 

        def dfs(nodo):
            if estado.get(nodo, 0) == 1:
                return True
            if estado.get(nodo, 0) == 2:
                return False

            estado[nodo] = 1

            if nodo in self.grafo:
                for vecino in self.grafo[nodo]:
                    if dfs(vecino):
                        return True

            estado[nodo] = 2
            return False

        for nodo in self.grafo:
            if estado.get(nodo, 0) == 0:
                if dfs(nodo):
                    return True

        return False