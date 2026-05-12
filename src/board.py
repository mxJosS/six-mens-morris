V = 'V'
BLANCO = 'Blanco'
NEGRO = 'Negro'
I = 'Ø' 

class TableroEEO:
    def __init__(self):
        # variable Turn
        self.Turn = BLANCO 
        
        # variable CD
        # variable CJ
        self.jugadores = {
            BLANCO: {'CD': 6, 'CJ': BLANCO}, 
            NEGRO:  {'CD': 6, 'CJ': NEGRO}
        }
        
        # variable O
        self.O = {}
        for X in range(1, 6): # variable X
            for Y in range(1, 6): # variable Y
                self.O[(X, Y)] = I 
                
        self.posiciones_validas = self._PosValida_Static()
        
        for pos in self.posiciones_validas:
            self.O[pos] = V 

    def _PosValida_Static(self):
        posiciones = []
        for X in range(1, 6): # variable X
            for Y in range(1, 6): # variable Y
                if X == 3 and Y == 3:
                    continue 
                anillo_ext = (abs(X - 3) == 2 and (abs(Y - 3) == 2 or Y == 3)) or (abs(Y - 3) == 2 and X == 3)
                anillo_int = (abs(X - 3) == 1 and (abs(Y - 3) == 1 or Y == 3)) or (abs(Y - 3) == 1 and X == 3)
                if anillo_ext or anillo_int:
                    posiciones.append((X, Y))
        return posiciones
