import random
from board import V

class IAHardcore:
    def __init__(self, tablero):
        self.tablero = tablero

    def mejor_opcion_colocar(self, cpu_color, opp_color):
        vacias = [pos for pos in self.tablero.posiciones_validas if self.tablero.estado_tablero[pos] == V]

        # Prioridad 1: Posiciones que completen un molino propio [EEO - Tabla 2]
        for pos in vacias:
            self.tablero.estado_tablero[pos] = cpu_color 
            if self.tablero.es_parte_de_molino(pos, cpu_color):
                self.tablero.estado_tablero[pos] = V 
                return pos
            self.tablero.estado_tablero[pos] = V

        # Prioridad 2: Posiciones que bloqueen un molino inminente del oponente [EEO - Tabla 2]
        for pos in vacias:
            self.tablero.estado_tablero[pos] = opp_color 
            if self.tablero.es_parte_de_molino(pos, opp_color):
                self.tablero.estado_tablero[pos] = V
                return pos
            self.tablero.estado_tablero[pos] = V

        # Prioridad 3: Mayor cantidad de intersecciones libres (mayor movilidad) [EEO - Tabla 2]
        mejor_pos = None
        max_libres = -1
        for pos in vacias:
            libres = sum(1 for ady in self.tablero.adyacencias[pos] if self.tablero.estado_tablero[ady] == V)
            if libres > max_libres:
                max_libres = libres
                mejor_pos = pos

        return mejor_pos if mejor_pos else random.choice(vacias)

    def mejor_opcion_quitar(self, cpu_color, opp_color):
        oponentes = [pos for pos in self.tablero.posiciones_validas if self.tablero.estado_tablero[pos] == opp_color]
        oponentes_validos = [pos for pos in oponentes if not self.tablero.es_parte_de_molino(pos, opp_color)]
        
        if not oponentes_validos:
            oponentes_validos = oponentes 

        # 4.3 Canicas que bloquean o tienen muchas opciones de moverse [EEO - Tabla 2]
        mejor_quitar = None
        max_movilidad = -1
        for pos in oponentes_validos:
            movilidad = sum(1 for ady in self.tablero.adyacencias[pos] if self.tablero.estado_tablero[ady] == V)
            if movilidad > max_movilidad:
                max_movilidad = movilidad
                mejor_quitar = pos
                
        return mejor_quitar if mejor_quitar else random.choice(oponentes_validos)

    def mejor_opcion_mover(self, cpu_color, opp_color):
        mis_fichas = [pos for pos in self.tablero.posiciones_validas if self.tablero.estado_tablero[pos] == cpu_color]
        movimientos_posibles = []

        for origen in mis_fichas:
            for destino in self.tablero.adyacencias[origen]:
                if self.tablero.estado_tablero[destino] == V:
                    movimientos_posibles.append((origen, destino))

        if not movimientos_posibles:
            return None, None

        # Prioridad 1: Mover para formar molino [EEO - Tabla 2]
        for origen, destino in movimientos_posibles:
            self.tablero.estado_tablero[origen] = V
            self.tablero.estado_tablero[destino] = cpu_color
            if self.tablero.es_parte_de_molino(destino, cpu_color):
                self.tablero.estado_tablero[origen] = cpu_color 
                self.tablero.estado_tablero[destino] = V
                return origen, destino
            self.tablero.estado_tablero[origen] = cpu_color
            self.tablero.estado_tablero[destino] = V

        # Si no hay oportunidad clara de molino, elige aleatorio
        return random.choice(movimientos_posibles)