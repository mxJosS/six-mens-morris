import random
from board import V

class IAFacil:
    def __init__(self, tablero):
        self.tablero = tablero

    def mejor_opcion_colocar(self, cpu_color, opp_color):
        vacias = [pos for pos in self.tablero.posiciones_validas if self.tablero.estado_tablero[pos] == V]
        return random.choice(vacias) if vacias else None

    def mejor_opcion_quitar(self, cpu_color, opp_color):
        oponentes = [pos for pos in self.tablero.posiciones_validas if self.tablero.estado_tablero[pos] == opp_color]
        oponentes_validos = [pos for pos in oponentes if not self.tablero.es_parte_de_molino(pos, opp_color)]
        
        if not oponentes_validos:
            oponentes_validos = oponentes # Excepción si todas están en molino
            
        return random.choice(oponentes_validos) if oponentes_validos else None

    def mejor_opcion_mover(self, cpu_color, opp_color):
        mis_fichas = [pos for pos in self.tablero.posiciones_validas if self.tablero.estado_tablero[pos] == cpu_color]
        movimientos = []
        for origen in mis_fichas:
            for dest in self.tablero.adyacencias[origen]:
                if self.tablero.estado_tablero[dest] == V:
                    movimientos.append((origen, dest))
                    
        return random.choice(movimientos) if movimientos else (None, None)