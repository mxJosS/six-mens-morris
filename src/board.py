# src/board.py

V = 'V'
BLANCO = 'Blanco'
NEGRO = 'Negro'

class TableroEEO:
    def __init__(self):
        self.Tur = BLANCO
        self.jugadores = {
            BLANCO: {'CD': 6, 'CJ': BLANCO},
            NEGRO:  {'CD': 6, 'CJ': NEGRO}
        }
        
        self.posiciones_validas = [
            (1, 1), (3, 1), (5, 1),
            (2, 2), (3, 2), (4, 2),
            (1, 3), (2, 3), (4, 3), (5, 3),
            (2, 4), (3, 4), (4, 4),
            (1, 5), (3, 5), (5, 5)
        ]
        
        # Grafo de conexiones
        self.adyacencias = {
            (1, 1): [(3, 1), (1, 3)], (3, 1): [(1, 1), (5, 1), (3, 2)], (5, 1): [(3, 1), (5, 3)],
            (2, 2): [(3, 2), (2, 3)], (3, 2): [(2, 2), (4, 2), (3, 1)], (4, 2): [(3, 2), (4, 3)],
            (1, 3): [(1, 1), (1, 5), (2, 3)], (2, 3): [(1, 3), (2, 2), (2, 4)],
            (4, 3): [(5, 3), (4, 2), (4, 4)], (5, 3): [(4, 3), (5, 1), (5, 5)],
            (2, 4): [(3, 4), (2, 3)], (3, 4): [(2, 4), (4, 4), (3, 5)], (4, 4): [(3, 4), (4, 3)],
            (1, 5): [(3, 5), (1, 3)], (3, 5): [(1, 5), (5, 5), (3, 4)], (5, 5): [(3, 5), (5, 3)]
        }
        
        # Líneas de 3
        self.molinos_posibles = [
            [(1, 1), (3, 1), (5, 1)], [(1, 5), (3, 5), (5, 5)], 
            [(1, 1), (1, 3), (1, 5)], [(5, 1), (5, 3), (5, 5)], 
            [(2, 2), (3, 2), (4, 2)], [(2, 4), (3, 4), (4, 4)], 
            [(2, 2), (2, 3), (2, 4)], [(4, 2), (4, 3), (4, 4)]  
        ]
        
        self.estado_tablero = {pos: V for pos in self.posiciones_validas}

    def es_parte_de_molino(self, pos, color):
        for molino in self.molinos_posibles:
            if pos in molino:
                if all(self.estado_tablero[p] == color for p in molino):
                    return True
        return False