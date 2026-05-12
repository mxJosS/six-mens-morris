# src/views.py
import arcade
import math
import time
from board import TableroEEO, V, BLANCO, NEGRO
from operadores import ControladorEEO

SCREEN_WIDTH = 600
SCREEN_HEIGHT = 600
SCREEN_TITLE = "Six Men's Morris - Edición Clásica"
MARGEN = 100
PASO = (SCREEN_WIDTH - 2 * MARGEN) / 4 
COLOR_FOND_MADERA = arcade.color.BURLYWOOD 
COLOR_LINEA_TABLERO = (50, 40, 30) 
COLOR_NODO_VACIO = arcade.color.DARK_TAN 
COLOR_HOVER_BOTON = (180, 160, 140, 100) 
COLOR_TEXTO_TITULO = arcade.color.MAROON
COLOR_SOMBRA_TITULO = (150, 100, 50, 150)
COLOR_TEXTO_MENU = arcade.color.DARK_SLATE_GRAY
COLOR_TEXTO_JUEGO = arcade.color.JET
COLOR_PANEL_REGLAS_BK = arcade.color.WHITE_SMOKE
COLOR_PANEL_REGLAS_BORDE = arcade.color.SADDLE_BROWN

def dibujar_canica_3d(px, py, ocupacion, seleccionada=False, tiempo=0.0):
    arcade.draw_circle_filled(px + 3, py - 3, 20, (0, 0, 0, 100))
    if seleccionada:
        radio_pulso = 26 + math.sin(tiempo * 6) * 4
        arcade.draw_circle_filled(px, py, radio_pulso, (255, 215, 0, 150))
        arcade.draw_circle_outline(px, py, radio_pulso, arcade.color.GOLD, 3)
    if ocupacion == BLANCO:
        arcade.draw_circle_filled(px, py, 20, arcade.color.WHITE_SMOKE)
        arcade.draw_circle_outline(px, py, 20, arcade.color.DIM_GRAY, 2)
        arcade.draw_circle_filled(px - 5, py + 5, 6, (255, 255, 255, 180))
    elif ocupacion == NEGRO:
        arcade.draw_circle_filled(px, py, 20, arcade.color.JET)
        arcade.draw_circle_outline(px, py, 20, arcade.color.BLACK, 2)
        arcade.draw_circle_filled(px - 5, py + 5, 6, (100, 100, 100, 180))

def dibujar_panel_biselado(left, right, bottom, top, color_fondo, color_borde, grosor_borde=3):
    arcade.draw_lrbt_rectangle_filled(left, right, bottom, top, color_fondo)
    color_borde_claro = tuple(min(255, c + 30) for c in color_borde)
    color_borde_oscuro = tuple(max(0, c - 30) for c in color_borde)
    arcade.draw_line(left, top, right, top, color_borde_claro, grosor_borde)
    arcade.draw_line(left, bottom, left, top, color_borde_claro, grosor_borde)
    arcade.draw_line(right, bottom, right, top, color_borde_oscuro, grosor_borde)
    arcade.draw_line(left, bottom, right, bottom, color_borde_oscuro, grosor_borde)

class MenuView(arcade.View):
    def __init__(self):
        super().__init__()
        self.texto_titulo = arcade.Text("Six Men's Morris", SCREEN_WIDTH / 2, SCREEN_HEIGHT / 2 + 160, COLOR_TEXTO_TITULO, font_size=36, bold=True, anchor_x="center")
        self.texto_titulo_sombra = arcade.Text("Six Men's Morris", SCREEN_WIDTH / 2 + 2, SCREEN_HEIGHT / 2 + 158, COLOR_SOMBRA_TITULO, font_size=36, bold=True, anchor_x="center")
        self.texto_equipo = arcade.Text("Proyecto Integrador Equipo 1", SCREEN_WIDTH / 2, SCREEN_HEIGHT / 2 + 100, COLOR_TEXTO_MENU, font_size=16, anchor_x="center", bold=True)
        self.texto_nombres = arcade.Text("Jose Angel Espinosa García\nHermione Sharis Pech Poot\nSusan Jackeline Chin Tec\nLuis Fernando López Kú", SCREEN_WIDTH / 2, SCREEN_HEIGHT / 2 + 30, arcade.color.BLACK, font_size=12, anchor_x="center", align="center", multiline=True, width=300)
        self.texto_instruccion = arcade.Text("Selecciona la dificultad para empezar:", SCREEN_WIDTH / 2, SCREEN_HEIGHT / 2 - 50, arcade.color.DARK_GRAY, font_size=14, anchor_x="center")
        self.texto_btn_facil = arcade.Text("MODO FÁCIL", SCREEN_WIDTH / 2, SCREEN_HEIGHT / 2 - 110, arcade.color.WHITE, font_size=14, bold=True, anchor_x="center", anchor_y="center")
        self.texto_btn_hardcore = arcade.Text("MODO HARDCORE", SCREEN_WIDTH / 2, SCREEN_HEIGHT / 2 - 170, arcade.color.WHITE, font_size=14, bold=True, anchor_x="center", anchor_y="center")
        self.hover_facil = False
        self.hover_hardcore = False

    def on_show_view(self): arcade.set_background_color(COLOR_FOND_MADERA)
    def on_mouse_motion(self, x, y, dx, dy):
        left, right = 200, 400
        self.hover_facil = (left < x < right) and (167.5 < y < 212.5)
        self.hover_hardcore = (left < x < right) and (107.5 < y < 152.5)
    def on_draw(self):
        self.clear()
        arcade.draw_lrbt_rectangle_filled(0, SCREEN_WIDTH, 0, SCREEN_HEIGHT, (255, 255, 255, 60))
        self.texto_titulo_sombra.draw()
        self.texto_titulo.draw()
        self.texto_equipo.draw()
        self.texto_nombres.draw()
        self.texto_instruccion.draw()
        color_facil = arcade.color.BLUE_SAPPHIRE if self.hover_facil else arcade.color.CORNFLOWER_BLUE
        dibujar_panel_biselado(200, 400, 167.5, 212.5, color_facil, arcade.color.BLACK)
        self.texto_btn_facil.draw()
        color_hard = arcade.color.MAROON if self.hover_hardcore else arcade.color.DARK_RED
        dibujar_panel_biselado(200, 400, 107.5, 152.5, color_hard, arcade.color.BLACK)
        self.texto_btn_hardcore.draw()
        dibujar_canica_3d(SCREEN_WIDTH / 2 - 180, SCREEN_HEIGHT / 2 + 160, BLANCO)
        dibujar_canica_3d(SCREEN_WIDTH / 2 + 180, SCREEN_HEIGHT / 2 + 160, NEGRO)

    def on_mouse_press(self, x, y, button, modifiers):
        if button == arcade.MOUSE_BUTTON_LEFT:
            if (200 < x < 400) and (167.5 < y < 212.5): self.window.show_view(GameView("facil"))
            elif (200 < x < 400) and (107.5 < y < 152.5): self.window.show_view(GameView("hardcore"))

class GameView(arcade.View):
    def __init__(self, dificultad_elegida):
        super().__init__()
        arcade.set_background_color(COLOR_FOND_MADERA) 
        self.logica = TableroEEO()
        self.controlador = ControladorEEO(self.logica)
        self.mostrar_reglas = False
        self.dificultad = dificultad_elegida
        self.ultimo_tiempo_cpu = 0 
        self.tiempo_animacion = 0.0 
        self.ultima_pos_ia = None
        self.timer_resaltado_ia = 0.0
        self.btn_reiniciar = {"x": SCREEN_WIDTH - 80, "y": SCREEN_HEIGHT - 25, "w": 100, "h": 30}
        self.btn_terminar = {"x": SCREEN_WIDTH - 80, "y": SCREEN_HEIGHT - 60, "w": 100, "h": 30}
        self.texto_blancas = arcade.Text("", 20, SCREEN_HEIGHT - 30, arcade.color.BLACK, 14, bold=True)
        self.texto_negras = arcade.Text("", 20, SCREEN_HEIGHT - 55, arcade.color.BLACK, 14, bold=True)
        self.texto_dificultad = arcade.Text(f"Modo: {self.dificultad.upper()}", 20, 75, arcade.color.DARK_RED, 12, bold=True)
        self.texto_boton_r = arcade.Text("Presiona 'R' para Reglas", 20, 50, arcade.color.DARK_BLUE, 12, bold=True)
        self.texto_btn_reiniciar = arcade.Text("Reiniciar", self.btn_reiniciar['x'], self.btn_reiniciar['y'], arcade.color.BLACK, 12, bold=True, anchor_x="center", anchor_y="center")
        self.texto_btn_terminar = arcade.Text("Terminar", self.btn_terminar['x'], self.btn_terminar['y'], arcade.color.WHITE, 12, bold=True, anchor_x="center", anchor_y="center")
        texto_reglas = ("REGLAS DEL JUEGO (Six Men's Morris)\n\nOBJETIVO:\nDejar al oponente con solo 2 fichas o sin movimientos.\n\nFASES DEL JUEGO:\n1. Colocación: Túrnense para poner una ficha en puntos vacíos.\n2. Formar Molinos: Si alineas 3 fichas propias, puedes retirar\n   una ficha del oponente (que no esté en un molino).\n3. Movimiento: Cuando se acaben las 6 fichas iniciales,\n   mueve tus fichas a puntos adyacentes vacíos.\n\nFIN DEL JUEGO:\nSe gana cuando el rival se queda con 2 fichas (ya no puede\nformar molinos) o cuando está totalmente bloqueado.\n\nPresiona 'R' para cerrar.")
        self.texto_reglas_obj = arcade.Text(texto_reglas, SCREEN_WIDTH / 2, SCREEN_HEIGHT / 2, arcade.color.BLACK, 14, align="center", anchor_x="center", anchor_y="center", multiline=True, width=500)

    def convertir_logica_a_pixeles(self, x_logico, y_logico): return MARGEN + (x_logico - 1) * PASO, MARGEN + (y_logico - 1) * PASO

    def on_update(self, delta_time):
        self.tiempo_animacion += delta_time
        if self.timer_resaltado_ia > 0: self.timer_resaltado_ia -= delta_time
        if self.logica.Turn == NEGRO and not self.controlador.JuegoTerminado:
            if time.time() - self.ultimo_tiempo_cpu > 1.5:
                estado_previo = self.logica.O.copy()
                self.controlador.jugar_cpu(self.dificultad)
                for pos, color in self.logica.O.items():
                    if estado_previo[pos] != color and color != V:
                        self.ultima_pos_ia = pos
                        self.timer_resaltado_ia = 1.2 
                        break
                self.ultimo_tiempo_cpu = time.time()
        else: self.ultimo_tiempo_cpu = time.time() 

    def on_draw(self):
        self.clear()
        arcade.draw_lrbt_rectangle_filled(0, SCREEN_WIDTH, 0, SCREEN_HEIGHT, (255, 255, 255, 60))
        self.dibujar_lineas_tablero()
        self.dibujar_nodos_y_canicas()
        self.dibujar_botones_superiores()
        self.dibujar_interfaz_texto()
        if self.mostrar_reglas: self.dibujar_ventana_reglas()

    def dibujar_botones_superiores(self):
        dibujar_panel_biselado(self.btn_reiniciar['x']-50, self.btn_reiniciar['x']+50, self.btn_reiniciar['y']-15, self.btn_reiniciar['y']+15, arcade.color.LIGHT_GRAY, arcade.color.BLACK, 2)
        self.texto_btn_reiniciar.draw()
        dibujar_panel_biselado(self.btn_terminar['x']-50, self.btn_terminar['x']+50, self.btn_terminar['y']-15, self.btn_terminar['y']+15, arcade.color.INDIAN_RED, arcade.color.BLACK, 2)
        self.texto_btn_terminar.draw()

    def on_mouse_press(self, x, y, button, modifiers):
        if self.mostrar_reglas: self.mostrar_reglas = False; return
        if button == arcade.MOUSE_BUTTON_LEFT:
            if abs(x - self.btn_reiniciar['x']) < 50 and abs(y - self.btn_reiniciar['y']) < 15: self.window.show_view(GameView(self.dificultad)); return
            if abs(x - self.btn_terminar['x']) < 50 and abs(y - self.btn_terminar['y']) < 15: self.window.show_view(MenuView()); return
            for (X_log, Y_log) in self.logica.posiciones_validas:
                px, py = self.convertir_logica_a_pixeles(X_log, Y_log)
                if abs(x - px) < 20 and abs(y - py) < 20: self.controlador.procesar_clic(X_log, Y_log); break

    def on_key_press(self, symbol, modifiers):
        if symbol == arcade.key.R: self.mostrar_reglas = not self.mostrar_reglas
    def dibujar_ventana_reglas(self):
        arcade.draw_lrbt_rectangle_filled(0, SCREEN_WIDTH, 0, SCREEN_HEIGHT, (0, 0, 0, 150))
        arcade.draw_lrbt_rectangle_filled(40, SCREEN_WIDTH - 40, 60, SCREEN_HEIGHT - 60, COLOR_PANEL_REGLAS_BK)
        arcade.draw_lrbt_rectangle_outline(40, SCREEN_WIDTH - 40, 60, SCREEN_HEIGHT - 60, COLOR_PANEL_REGLAS_BORDE, 4)
        self.texto_reglas_obj.draw()

    def dibujar_lineas_tablero(self):
        grosor = 6 
        arcade.draw_line(*self.convertir_logica_a_pixeles(1,1), *self.convertir_logica_a_pixeles(1,5), COLOR_LINEA_TABLERO, grosor)
        arcade.draw_line(*self.convertir_logica_a_pixeles(2,2), *self.convertir_logica_a_pixeles(2,4), COLOR_LINEA_TABLERO, grosor)
        arcade.draw_line(*self.convertir_logica_a_pixeles(3,1), *self.convertir_logica_a_pixeles(3,2), COLOR_LINEA_TABLERO, grosor)
        arcade.draw_line(*self.convertir_logica_a_pixeles(3,4), *self.convertir_logica_a_pixeles(3,5), COLOR_LINEA_TABLERO, grosor)
        arcade.draw_line(*self.convertir_logica_a_pixeles(4,2), *self.convertir_logica_a_pixeles(4,4), COLOR_LINEA_TABLERO, grosor)
        arcade.draw_line(*self.convertir_logica_a_pixeles(5,1), *self.convertir_logica_a_pixeles(5,5), COLOR_LINEA_TABLERO, grosor)
        arcade.draw_line(*self.convertir_logica_a_pixeles(1,1), *self.convertir_logica_a_pixeles(5,1), COLOR_LINEA_TABLERO, grosor)
        arcade.draw_line(*self.convertir_logica_a_pixeles(1,3), *self.convertir_logica_a_pixeles(2,3), COLOR_LINEA_TABLERO, grosor)
        arcade.draw_line(*self.convertir_logica_a_pixeles(2,2), *self.convertir_logica_a_pixeles(4,2), COLOR_LINEA_TABLERO, grosor)
        arcade.draw_line(*self.convertir_logica_a_pixeles(2,4), *self.convertir_logica_a_pixeles(4,4), COLOR_LINEA_TABLERO, grosor)
        arcade.draw_line(*self.convertir_logica_a_pixeles(4,3), *self.convertir_logica_a_pixeles(5,3), COLOR_LINEA_TABLERO, grosor)
        arcade.draw_line(*self.convertir_logica_a_pixeles(1,5), *self.convertir_logica_a_pixeles(5,5), COLOR_LINEA_TABLERO, grosor)

    def dibujar_nodos_y_canicas(self):
        for (X_logico, Y_logico) in self.logica.posiciones_validas:
            ocupacion = self.logica.O.get((X_logico, Y_logico), V)
            px, py = self.convertir_logica_a_pixeles(X_logico, Y_logico)
            arcade.draw_circle_filled(px + 2, py - 2, 12, (0, 0, 0, 80))
            arcade.draw_circle_filled(px, py, 12, COLOR_NODO_VACIO)
            arcade.draw_circle_outline(px, py, 12, COLOR_LINEA_TABLERO, 2)
            if self.ultima_pos_ia == (X_logico, Y_logico) and self.timer_resaltado_ia > 0:
                arcade.draw_circle_outline(px, py, 25, (255, 0, 0, int(self.timer_resaltado_ia * 200)), 3)
            dibujar_canica_3d(px, py, ocupacion, self.controlador.CanicaSeleccionada == (X_logico, Y_logico), self.tiempo_animacion)

    def dibujar_interfaz_texto(self):
        self.texto_blancas.text = f"Reserva Blancas: {self.logica.jugadores[BLANCO]['CD']}"
        self.texto_negras.text = f"Reserva Negras: {self.logica.jugadores[NEGRO]['CD']}"
        self.texto_blancas.draw(); self.texto_negras.draw(); self.texto_boton_r.draw(); self.texto_dificultad.draw()
        centro_x = SCREEN_WIDTH / 2
        if self.controlador.JuegoTerminado:
            arcade.draw_lrbt_rectangle_filled(0, SCREEN_WIDTH, 0, SCREEN_HEIGHT, (255, 255, 255, 200))
            arcade.draw_text(f"¡GANARON LAS {self.controlador.Ganador.upper()}!", centro_x, SCREEN_HEIGHT / 2, arcade.color.GREEN, 24, bold=True, anchor_x="center")
        else:
            bg_color = arcade.color.WHITE_SMOKE if self.logica.Turn == BLANCO else arcade.color.JET
            text_color = arcade.color.BLACK if self.logica.Turn == BLANCO else arcade.color.WHITE
            dibujar_panel_biselado(centro_x - 140, centro_x + 140, 15, 85, bg_color, arcade.color.BLACK)
            dibujar_canica_3d(centro_x - 100, 50, self.logica.Turn)
            if self.logica.Turn == NEGRO:
                arcade.draw_circle_outline(centro_x - 100, 50, 20 * (1.0 + math.sin(self.tiempo_animacion * 5) * 0.1), arcade.color.RED, 2)
            arcade.draw_text(f"TURNO: {self.logica.Turn.upper()}", centro_x - 70, 55, text_color, 14, bold=True)
            if self.controlador.MolinoVerificado:
                alerta_color = arcade.color.RED if math.sin(self.tiempo_animacion * 8) > 0 else text_color
                arcade.draw_text("¡ELIMINA UNA CANICA RIVAL!", centro_x - 70, 35, alerta_color, 11, bold=True)
            else:
                fase = "Coloca una canica" if self.logica.jugadores[self.logica.Turn]['CD'] > 0 else "Mueve una canica"
                if self.logica.Turn == NEGRO: fase = "IA pensando..."
                arcade.draw_text(f"Fase actual: {fase}", centro_x - 70, 35, text_color, 11)
