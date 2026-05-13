import random
from board import V, BLANCO, NEGRO

class ControladorEEO:
    def __init__(self, tablero):
        self.tablero = tablero
        # variable CanicaSeleccionada
        self.CanicaSeleccionada = None 
        # variable MolinoVerificado
        self.MolinoVerificado = False 
        # variable Ganador
        self.Ganador = None 
        # variable JuegoTerminado
        self.JuegoTerminado = False
        
        # Variables y Atributos extraídos del Documento Word
        self.Turn = 'Blanco'      # {V, Blanco, Negro}
        self.X = None             
        self.Y = None             
        self.O = 'V'            
        self.CD = {'Blanco': 6, 'Negro': 6} 
        self.CJ = 'Blanco'        
        self.PuedeEliminar = False

    def PosValida(self, X, Y): # variable X, variable Y
        return (X, Y) in self.tablero.posiciones_validas

    def AdyacenteVertical(self, X, Y): # variable X, variable Y
        ady = []
        for NY in range(1, 6):
            if NY != Y and self.PosValida(X, NY):
                if X in (1, 5): 
                    if abs(NY - Y) == 2: ady.append((X, NY))
                elif X in (2, 4): 
                    if abs(NY - Y) == 1: ady.append((X, NY))
                elif X == 3: 
                    if (Y == 1 and NY == 2) or (Y == 2 and NY == 1): ady.append((X, NY))
                    if (Y == 4 and NY == 5) or (Y == 5 and NY == 4): ady.append((X, NY))
        return ady

    def AdyacenteHorizontal(self, X, Y): # variable X, variable Y
        ady = []
        for NX in range(1, 6):
            if NX != X and self.PosValida(NX, Y):
                if Y in (1, 5): 
                    if abs(NX - X) == 2: ady.append((NX, Y))
                elif Y in (2, 4): 
                    if abs(NX - X) == 1: ady.append((NX, Y))
                elif Y == 3: 
                    if (X == 1 and NX == 2) or (X == 2 and NX == 1): ady.append((NX, Y))
                    if (X == 4 and NX == 5) or (X == 5 and NX == 4): ady.append((NX, Y))
        return ady

    def Molino(self, X, Y): # variable X, variable Y
        if not self.PosValida(X, Y): return False
        color = self.tablero.O.get((X, Y))
        if color == V: return False
        return self.LineaHorizontal(X, Y) or self.LineaVertical(X, Y)

    def BloqueaMolino(self, X, Y):
        if not self.PosValida(X, Y): return False
        if self.tablero.O.get((X, Y)) != V: return False
        return self.LineaHorizontal(X, Y) or self.LineaVertical(X, Y)


    def LineaHorizontal(self, X, Y): # variable X, variable Y
        color = self.tablero.O.get((X, Y))
        if color == V or color == 'Ø': return False
        
        # En Six Men's Morris no hay líneas horizontales de 3 en Y=3
        if Y == 3: return False
        
        xs = [1, 3, 5] if Y in (1, 5) else [2, 3, 4]
        if X not in xs: return False
        return all(self.tablero.O.get((xi, Y)) == color for xi in xs)
                
    def LineaVertical(self, X, Y): # variable X, variable Y
        color = self.tablero.O.get((X, Y))
        if color == V or color == 'Ø': return False
        
        # En Six Men's Morris no hay líneas verticales de 3 en X=3
        if X == 3: return False
        
        ys = [1, 3, 5] if X in (1, 5) else [2, 3, 4]
        if Y not in ys: return False
        return all(self.tablero.O.get((X, yi)) == color for yi in ys)

    def MovimientoVertical(self, X, Y): # variable X, variable Y
        if self.tablero.O.get((X, Y)) != self.tablero.Turn: return []
        return [dest for dest in self.AdyacenteVertical(X, Y) if self.tablero.O.get(dest) == V]

    def MovimientoHorizontal(self, X, Y): # variable X, variable Y
        if self.tablero.O.get((X, Y)) != self.tablero.Turn: return []
        return [dest for dest in self.AdyacenteHorizontal(X, Y) if self.tablero.O.get(dest) == V]

    def Movilidad(self, X, Y): # variable X, variable Y
        # variable Movilidad
        return len(self.MovimientoVertical(X, Y)) + len(self.MovimientoHorizontal(X, Y))

    # --- PREDICADOS NUEVOS (Basados en el documento) ---

    def BloqueoHorizontal(self, X, Y):
        Turn_Opp = NEGRO if self.tablero.Turn == BLANCO else BLANCO
        if Y == 3: return False
        xs = [1, 3, 5] if Y in (1, 5) else [2, 3, 4]
        if X not in xs: return False
        count = 0
        for xi in xs:
            if xi != X and self.tablero.O.get((xi, Y)) == Turn_Opp:
                count += 1
        return count >= 2

    def BloqueoVertical(self, X, Y):
        Turn_Opp = NEGRO if self.tablero.Turn == BLANCO else BLANCO
        if X == 3: return False
        ys = [1, 3, 5] if X in (1, 5) else [2, 3, 4]
        if Y not in ys: return False
        count = 0
        for yi in ys:
            if yi != Y and self.tablero.O.get((X, yi)) == Turn_Opp:
                count += 1
        return count >= 2

    def Bloqueo(self, X, Y):
        # OPERADOR: Bloquear molino inminente
        return self.PosValida(X, Y) and self.tablero.O.get((X, Y)) == V and (self.BloqueoHorizontal(X, Y) or self.BloqueoVertical(X, Y))

    def AmenazaMolino(self, X, Y):
        # OPERADOR: AmenazaMolino(X,Y)
        # Priorizar canicas que están a punto de formar molino (tienen 2 en línea)
        color_piece = self.tablero.O.get((X, Y))
        if color_piece == V or color_piece == 'Ø': return False
        
        is_placement = self.tablero.jugadores[color_piece]['CD'] > 0
        
        def es_alcanzable(ex, ey, p1x, p1y, p2x, p2y):
            if is_placement:
                return True
            adyacentes = self.AdyacenteHorizontal(ex, ey) + self.AdyacenteVertical(ex, ey)
            for nx, ny in adyacentes:
                if (nx, ny) not in ((p1x, p1y), (p2x, p2y)):
                    if self.tablero.O.get((nx, ny)) == color_piece:
                        return True
            return False

        # Revisa linea horizontal
        xs = []
        if Y in (1, 5) and X in (1, 3, 5): xs = [1, 3, 5]
        elif Y in (2, 4) and X in (2, 3, 4): xs = [2, 3, 4]
        if xs:
            others = [(xi, Y) for xi in xs if xi != X]
            val1 = self.tablero.O.get(others[0])
            val2 = self.tablero.O.get(others[1])
            if val1 == color_piece and val2 == V:
                if es_alcanzable(others[1][0], others[1][1], X, Y, others[0][0], others[0][1]):
                    return True
            elif val1 == V and val2 == color_piece:
                if es_alcanzable(others[0][0], others[0][1], X, Y, others[1][0], others[1][1]):
                    return True
        
        # Revisa linea vertical
        ys = []
        if X in (1, 5) and Y in (1, 3, 5): ys = [1, 3, 5]
        elif X in (2, 4) and Y in (2, 3, 4): ys = [2, 3, 4]
        if ys:
            others = [(X, yi) for yi in ys if yi != Y]
            val1 = self.tablero.O.get(others[0])
            val2 = self.tablero.O.get(others[1])
            if val1 == color_piece and val2 == V:
                if es_alcanzable(others[1][0], others[1][1], X, Y, others[0][0], others[0][1]):
                    return True
            elif val1 == V and val2 == color_piece:
                if es_alcanzable(others[0][0], others[0][1], X, Y, others[1][0], others[1][1]):
                    return True
        return False

    def Bloquea(self, X, Y):
        # OPERADOR: Canicas que bloquean tus movimientos
        color_piece = self.tablero.O.get((X, Y))
        Turn_Actual = self.tablero.Turn
        if color_piece == V or color_piece == Turn_Actual: return False
        for nx, ny in self.AdyacenteHorizontal(X, Y) + self.AdyacenteVertical(X, Y):
            if self.tablero.O.get((nx, ny)) == Turn_Actual:
                return True
        return False

    def BloqueoMovimiento(self, X, Y):
        # OPERADOR: BloqueoMovimiento(X,Y)
        return self.Bloqueo(X, Y)

    def Presion(self, X, Y):
        # OPERADOR: Presion(X,Y) - Canicas que tienen muchas opciones de moverse
        # Evalúa si la canica enemiga tiene gran movilidad
        return self.Movilidad(X, Y) >= 2

    def ElegirCasilla(self, Turn):
        # OPERADOR: ElegirCasilla = { (X,Y) | Turn ∈ {Blanco, Negro} ∧ O(X,Y) = V ∧ PosValida(X,Y) ∧ CD > 0 }
        return [pos for pos in self.tablero.posiciones_validas if self.tablero.O.get(pos) == V]


    # ---------------------------------------------------------------------
    # TABLA 2. OPERADORES
    # ---------------------------------------------------------------------

    def ColocarCanica(self, X, Y, Turn_Actual): # variable X, variable Y
        # OPERADOR: Colocar canica en el tablero
        if self.tablero.O.get((X, Y)) == V:
            self.tablero.O[(X, Y)] = Turn_Actual
            self.tablero.jugadores[Turn_Actual]['CD'] -= 1
            # OPERADOR: Evaluar / Verificar Molino
            if self.Molino(X, Y):
                self.MolinoVerificado = True 
            else:
                self._cambiar_turno() 
            return True
        return False

    def MoverCanica(self, X, Y, Turn_Actual): # variable X, variable Y
        # OPERADOR: Mover canica
        O_XY = self.tablero.O.get((X, Y))
        if O_XY == Turn_Actual:
            self.CanicaSeleccionada = (X, Y) 
            return True 
        if self.CanicaSeleccionada and O_XY == V:
            # OPERADOR: Mover canica verticalmente / horizontalmente
            ady_v = self.MovimientoVertical(*self.CanicaSeleccionada)
            ady_h = self.MovimientoHorizontal(*self.CanicaSeleccionada)
            if (X, Y) in ady_v or (X, Y) in ady_h:
                self.tablero.O[self.CanicaSeleccionada] = V
                self.tablero.O[(X, Y)] = Turn_Actual
                self.CanicaSeleccionada = None 
                # OPERADOR: Evaluar / Verificar Molino
                if self.Molino(X, Y):
                    self.MolinoVerificado = True
                else:
                    self._cambiar_turno()
                return True
        self.CanicaSeleccionada = None
        return True 

    def QuitarCanica(self, X, Y, Turn_Actual): # variable X, variable Y
        # OPERADOR: Quitar canica seleccionada
        Turn_Opp = NEGRO if Turn_Actual == BLANCO else BLANCO
        if self.tablero.O.get((X, Y)) == Turn_Opp:
            todas_protegidas = True
            for pos in self.tablero.posiciones_validas:
                if self.tablero.O.get(pos) == Turn_Opp:
                    if not self.Molino(pos[0], pos[1]):
                        todas_protegidas = False
                        break
            if self.Molino(X, Y) and not todas_protegidas:
                return False 
            self.tablero.O[(X, Y)] = V
            self.MolinoVerificado = False 
            self._cambiar_turno() 
            return True
        return False

    def DeclararVictoria(self):
        # OPERADOR: Declarar Victoria
        if self.tablero.jugadores[BLANCO]['CD'] == 0 and self.tablero.jugadores[NEGRO]['CD'] == 0:
            piezas_blancas = list(self.tablero.O.values()).count(BLANCO)
            piezas_negras = list(self.tablero.O.values()).count(NEGRO)
            if piezas_blancas <= 2:
                self.Ganador = NEGRO
                self.JuegoTerminado = True
            elif piezas_negras <= 2:
                self.Ganador = BLANCO
                self.JuegoTerminado = True
            elif not self.MovimientoValido(self.tablero.Turn):
                self.Ganador = NEGRO if self.tablero.Turn == BLANCO else BLANCO
                self.JuegoTerminado = True

    def MovimientoValido(self, Turn_Actual):
        for pos in self.tablero.posiciones_validas:
            if self.tablero.O.get(pos) == Turn_Actual:
                if self.Movilidad(*pos) > 0:
                    return True
        return False

    # ---------------------------------------------------------------------
    # PARTE INTELIGENTE (OPERADORES DE IA)
    # ---------------------------------------------------------------------

    def Mejor_Opcion(self, Turn_CPU, Turn_Opp): # variable X, variable Y
        # OPERADOR: Elegir casilla para colocar
        vacias = [pos for pos in self.tablero.posiciones_validas if self.tablero.O.get(pos) == V]
        
        # 1. FORMAR MOLINO
        for pos in vacias:
            self.tablero.O[pos] = Turn_CPU 
            if self.Molino(pos[0], pos[1]):
                self.tablero.O[pos] = V 
                return pos
            self.tablero.O[pos] = V
            
        # 2. BLOQUEAR MOLINO
        for pos in vacias:
            if self.Bloqueo(pos[0], pos[1]):
                return pos
                
        # 3. MOVILIDAD
        mejor_pos = None
        max_m = -1
        for pos in vacias:
            m = self.Movilidad(pos[0], pos[1])
            if m > max_m:
                max_m = m
                mejor_pos = pos
        return mejor_pos if mejor_pos else random.choice(vacias)

    def SeleccionarQuitar(self, Turn_CPU, Turn_Opp): # variable X, variable Y
        # OPERADOR: Seleccionar canica a quitar a beneficio del jugador
        oponentes = [pos for pos in self.tablero.posiciones_validas if self.tablero.O.get(pos) == Turn_Opp]
        oponentes_validos = [pos for pos in oponentes if not self.Molino(pos[0], pos[1])]
        if not oponentes_validos: oponentes_validos = oponentes 
        
        # 1. AMENAZA MOLINO
        for pos in oponentes_validos:
            if self.AmenazaMolino(pos[0], pos[1]):
                return pos
                
        # 2. BLOQUEA (Canicas que bloquean tus movimientos)
        for pos in oponentes_validos:
            if self.Bloquea(pos[0], pos[1]):
                return pos
                
        # 3. MOVILIDAD
        mejor_quitar = None
        max_m = -1
        for pos in oponentes_validos:
            m = self.Movilidad(pos[0], pos[1])
            if m > max_m:
                max_m = m
                mejor_quitar = pos
        return mejor_quitar if mejor_quitar else random.choice(oponentes_validos)

    def ElegirCanicaMover(self, Turn_CPU, Turn_Opp): # variable X, variable Y
        # OPERADOR: Elegir canica para mover
        mis_fichas = [pos for pos in self.tablero.posiciones_validas if self.tablero.O.get(pos) == Turn_CPU]
        movimientos_posibles = []
        for origen in mis_fichas:
            for dest in self.MovimientoVertical(*origen) + self.MovimientoHorizontal(*origen):
                movimientos_posibles.append((origen, dest))
        
        if not movimientos_posibles: return None, None
        
        # 1. FORMAR MOLINO
        for origen, destino in movimientos_posibles:
            self.tablero.O[origen] = V
            self.tablero.O[destino] = Turn_CPU
            if self.Molino(destino[0], destino[1]):
                self.tablero.O[origen] = Turn_CPU 
                self.tablero.O[destino] = V
                return origen, destino
            self.tablero.O[origen] = Turn_CPU
            self.tablero.O[destino] = V
            
        # 2. BLOQUEO MOVIMIENTO
        for origen, destino in movimientos_posibles:
            if self.BloqueoMovimiento(destino[0], destino[1]):
                return origen, destino
                
        # 3. MOVILIDAD
        mejor_mov = movimientos_posibles[0]
        max_h = -1
        for origen, destino in movimientos_posibles:
            h = self.Movilidad(destino[0], destino[1])
            if h > max_h:
                max_h = h
                mejor_mov = (origen, destino)
        return mejor_mov

    def _cambiar_turno(self):
        # variable Turn
        self.tablero.Turn = NEGRO if self.tablero.Turn == BLANCO else BLANCO
        self.DeclararVictoria() 

    def procesar_clic(self, X, Y): # variable X, variable Y
        if self.JuegoTerminado or not self.PosValida(X, Y) or self.tablero.Turn == NEGRO:
            return False
        Turn_Actual = self.tablero.Turn
        if self.MolinoVerificado: return self.QuitarCanica(X, Y, Turn_Actual)
        if self.tablero.jugadores[Turn_Actual]['CD'] > 0:
            return self.ColocarCanica(X, Y, Turn_Actual)
        else:
            return self.MoverCanica(X, Y, Turn_Actual)

    def jugar_cpu(self, dificultad):
        if self.JuegoTerminado or self.tablero.Turn == BLANCO: return False
        Turn_CPU = self.tablero.Turn
        Turn_Opp = BLANCO
        if self.MolinoVerificado:
            pos = self.SeleccionarQuitar(Turn_CPU, Turn_Opp)
            if pos: self.QuitarCanica(pos[0], pos[1], Turn_CPU)
            return True
        if self.tablero.jugadores[Turn_CPU]['CD'] > 0:
            if dificultad == "hardcore": pos = self.Mejor_Opcion(Turn_CPU, Turn_Opp)
            else:
                vacias = [p for p in self.tablero.posiciones_validas if self.tablero.O.get(p) == V]
                pos = random.choice(vacias) if vacias else None
            if pos: self.ColocarCanica(pos[0], pos[1], Turn_CPU)
            return True
        else:
            if dificultad == "hardcore": movimiento = self.ElegirCanicaMover(Turn_CPU, Turn_Opp)
            else:
                movs = []
                mis = [p for p in self.tablero.posiciones_validas if self.tablero.O.get(p) == Turn_CPU]
                for o in mis:
                    for d in self.MovimientoVertical(*o) + self.MovimientoHorizontal(*o): movs.append((o, d))
                movimiento = random.choice(movs) if movs else (None, None)
            if movimiento[0] and movimiento[1]:
                self.CanicaSeleccionada = movimiento[0]
                self.MoverCanica(movimiento[1][0], movimiento[1][1], Turn_CPU)
            return True
