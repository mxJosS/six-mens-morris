# src/operadores.py
from board import V, BLANCO, NEGRO

class ControladorEEO:
    def __init__(self, tablero):
        self.tablero = tablero
        self.canica_seleccionada = None 
        self.fase_quitar = False 
        self.ganador = None 

    def procesar_clic(self, x, y):
        if self.ganador or (x, y) not in self.tablero.posiciones_validas:
            return False

        jugador_actual = self.tablero.Tur

        if self.fase_quitar:
            return self.operador_quitar(x, y, jugador_actual)

        if self.tablero.jugadores[jugador_actual]['CD'] > 0:
            return self.operador_colocar(x, y, jugador_actual)
        else:
            return self.operador_mover(x, y, jugador_actual)

    def operador_colocar(self, x, y, jugador_actual):
        if self.tablero.estado_tablero[(x, y)] == V:
            self.tablero.estado_tablero[(x, y)] = jugador_actual
            self.tablero.jugadores[jugador_actual]['CD'] -= 1
            
            if self.tablero.es_parte_de_molino((x, y), jugador_actual):
                self.fase_quitar = True 
            else:
                self._cambiar_turno()
            return True
        return False

    def operador_mover(self, x, y, jugador_actual):
        estado_destino = self.tablero.estado_tablero[(x, y)]

        if estado_destino == jugador_actual:
            self.canica_seleccionada = (x, y)
            return True 

        if self.canica_seleccionada and estado_destino == V:
            if (x, y) in self.tablero.adyacencias[self.canica_seleccionada]:
                self.tablero.estado_tablero[self.canica_seleccionada] = V
                self.tablero.estado_tablero[(x, y)] = jugador_actual
                self.canica_seleccionada = None 
                
                if self.tablero.es_parte_de_molino((x, y), jugador_actual):
                    self.fase_quitar = True
                else:
                    self._cambiar_turno()
                return True
                
        self.canica_seleccionada = None
        return True 

    def operador_quitar(self, x, y, jugador_actual):
        oponente = NEGRO if jugador_actual == BLANCO else BLANCO
        
        if self.tablero.estado_tablero[(x, y)] == oponente:
            todas_protegidas = True
            for pos in self.tablero.posiciones_validas:
                if self.tablero.estado_tablero[pos] == oponente:
                    if not self.tablero.es_parte_de_molino(pos, oponente):
                        todas_protegidas = False
                        break
                        
            es_molino_actual = self.tablero.es_parte_de_molino((x, y), oponente)
            
            if es_molino_actual and not todas_protegidas:
                return False 
                
            self.tablero.estado_tablero[(x, y)] = V
            self.fase_quitar = False 
            self._cambiar_turno() 
            return True
            
        return False

    def _cambiar_turno(self):
        self.tablero.Tur = NEGRO if self.tablero.Tur == BLANCO else BLANCO
        self.verificar_ganador() 

    def verificar_ganador(self):
        if self.tablero.jugadores[BLANCO]['CD'] == 0 and self.tablero.jugadores[NEGRO]['CD'] == 0:
            
            piezas_blancas = list(self.tablero.estado_tablero.values()).count(BLANCO)
            piezas_negras = list(self.tablero.estado_tablero.values()).count(NEGRO)
            
            if piezas_blancas <= 2:
                self.ganador = NEGRO
                return
            elif piezas_negras <= 2:
                self.ganador = BLANCO
                return

            if not self._tiene_movimientos_posibles(self.tablero.Tur):
                self.ganador = NEGRO if self.tablero.Tur == BLANCO else BLANCO

    def _tiene_movimientos_posibles(self, jugador):
        for pos in self.tablero.posiciones_validas:
            if self.tablero.estado_tablero[pos] == jugador:
                for adyacente in self.tablero.adyacencias[pos]:
                    if self.tablero.estado_tablero[adyacente] == V:
                        return True
        return False