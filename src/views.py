# src/views.py
import arcade
from board import TableroEEO, V, BLANCO, NEGRO
from operadores import ControladorEEO

SCREEN_WIDTH = 600
SCREEN_HEIGHT = 600
SCREEN_TITLE = "Six Men's Morris - Proyecto Integrador Equipo 1"

MARGEN = 100
PASO = (SCREEN_WIDTH - 2 * MARGEN) / 4 

class GameView(arcade.Window):
    def __init__(self):
        super().__init__(SCREEN_WIDTH, SCREEN_HEIGHT, SCREEN_TITLE)
        arcade.set_background_color(arcade.color.WHEAT) 
        
        self.logica = TableroEEO()
        self.controlador = ControladorEEO(self.logica)
        self.mostrar_reglas = False
        
        self.texto_turno = arcade.Text("", 20, SCREEN_HEIGHT - 30, arcade.color.BLACK, 16, bold=True)
        self.texto_blancas = arcade.Text("", 20, 20, arcade.color.BLACK, 14)
        self.texto_negras = arcade.Text("", SCREEN_WIDTH - 200, 20, arcade.color.BLACK, 14)
        self.texto_boton_r = arcade.Text("Presiona 'R' para Reglas", SCREEN_WIDTH - 180, SCREEN_HEIGHT - 30, arcade.color.DARK_BLUE, 12, bold=True)

        texto_reglas = (
            "REGLAS DEL JUEGO (Six Men's Morris)\n\n"
            "OBJETIVO:\nDejar al oponente con solo 2 fichas o sin movimientos.\n\n"
            "FASES DEL JUEGO:\n"
            "1. Colocación: Túrnense para poner una ficha en puntos vacíos.\n"
            "2. Formar Molinos: Si alineas 3 fichas propias, puedes retirar\n"
            "   una ficha del oponente (que no esté en un molino).\n"
            "3. Movimiento: Cuando se acaben las 6 fichas iniciales,\n"
            "   mueve tus fichas a puntos adyacentes vacíos.\n\n"
            "FIN DEL JUEGO:\n"
            "Se gana cuando el rival se queda con 2 fichas (ya no puede\n"
            "formar molinos) o cuando está totalmente bloqueado.\n\n"
            "Presiona 'R' para cerrar."
        )
        self.texto_reglas_obj = arcade.Text(texto_reglas, SCREEN_WIDTH / 2, SCREEN_HEIGHT / 2, 
                                            arcade.color.BLACK, 14, align="center", 
                                            anchor_x="center", anchor_y="center", multiline=True, width=500)

    def convertir_logica_a_pixeles(self, x_logico, y_logico):
        return MARGEN + (x_logico - 1) * PASO, MARGEN + (y_logico - 1) * PASO

    def on_draw(self):
        self.clear()
        self.dibujar_lineas_tablero()
        self.dibujar_nodos_y_canicas()
        self.dibujar_interfaz_texto()
        if self.mostrar_reglas:
            self.dibujar_ventana_reglas()

    def on_mouse_press(self, x, y, button, modifiers):
        if self.mostrar_reglas:
            self.mostrar_reglas = False
            return

        if button == arcade.MOUSE_BUTTON_LEFT:
            for (x_log, y_log) in self.logica.posiciones_validas:
                px, py = self.convertir_logica_a_pixeles(x_log, y_log)
                
                if abs(x - px) < 20 and abs(y - py) < 20:
                    self.controlador.procesar_clic(x_log, y_log)
                    break

    def on_key_press(self, symbol, modifiers):
        if symbol == arcade.key.R:
            self.mostrar_reglas = not self.mostrar_reglas

    def dibujar_ventana_reglas(self):
        arcade.draw_lrbt_rectangle_filled(0, SCREEN_WIDTH, 0, SCREEN_HEIGHT, (0, 0, 0, 150))
        arcade.draw_lrbt_rectangle_filled(40, SCREEN_WIDTH - 40, 60, SCREEN_HEIGHT - 60, arcade.color.WHITE_SMOKE)
        arcade.draw_lrbt_rectangle_outline(40, SCREEN_WIDTH - 40, 60, SCREEN_HEIGHT - 60, arcade.color.BLACK, 3)
        self.texto_reglas_obj.draw()

    def dibujar_lineas_tablero(self):
        color_linea = arcade.color.BLACK
        grosor = 3
        arcade.draw_line(*self.convertir_logica_a_pixeles(1,1), *self.convertir_logica_a_pixeles(5,1), color_linea, grosor)
        arcade.draw_line(*self.convertir_logica_a_pixeles(1,5), *self.convertir_logica_a_pixeles(5,5), color_linea, grosor)
        arcade.draw_line(*self.convertir_logica_a_pixeles(1,1), *self.convertir_logica_a_pixeles(1,5), color_linea, grosor)
        arcade.draw_line(*self.convertir_logica_a_pixeles(5,1), *self.convertir_logica_a_pixeles(5,5), color_linea, grosor)
        arcade.draw_line(*self.convertir_logica_a_pixeles(2,2), *self.convertir_logica_a_pixeles(4,2), color_linea, grosor)
        arcade.draw_line(*self.convertir_logica_a_pixeles(2,4), *self.convertir_logica_a_pixeles(4,4), color_linea, grosor)
        arcade.draw_line(*self.convertir_logica_a_pixeles(2,2), *self.convertir_logica_a_pixeles(2,4), color_linea, grosor)
        arcade.draw_line(*self.convertir_logica_a_pixeles(4,2), *self.convertir_logica_a_pixeles(4,4), color_linea, grosor)
        arcade.draw_line(*self.convertir_logica_a_pixeles(3,1), *self.convertir_logica_a_pixeles(3,2), color_linea, grosor)
        arcade.draw_line(*self.convertir_logica_a_pixeles(3,4), *self.convertir_logica_a_pixeles(3,5), color_linea, grosor)
        arcade.draw_line(*self.convertir_logica_a_pixeles(1,3), *self.convertir_logica_a_pixeles(2,3), color_linea, grosor)
        arcade.draw_line(*self.convertir_logica_a_pixeles(4,3), *self.convertir_logica_a_pixeles(5,3), color_linea, grosor)

    def dibujar_nodos_y_canicas(self):
        for (x_logico, y_logico), ocupacion in self.logica.estado_tablero.items():
            px, py = self.convertir_logica_a_pixeles(x_logico, y_logico)
            
            if self.controlador.canica_seleccionada == (x_logico, y_logico):
                arcade.draw_circle_outline(px, py, 26, arcade.color.YELLOW, 4)
            
            if ocupacion == V:
                arcade.draw_circle_filled(px, py, 10, arcade.color.GRAY)
            elif ocupacion == BLANCO:
                arcade.draw_circle_filled(px, py, 20, arcade.color.WHITE)
                arcade.draw_circle_outline(px, py, 20, arcade.color.BLACK, 2)
            elif ocupacion == NEGRO:
                arcade.draw_circle_filled(px, py, 20, arcade.color.BLACK)

    def dibujar_interfaz_texto(self):
        blancas_cd = self.logica.jugadores[BLANCO]['CD']
        negras_cd = self.logica.jugadores[NEGRO]['CD']
        self.texto_blancas.text = f"Canicas Blancas: {blancas_cd}"
        self.texto_negras.text = f"Canicas Negras: {negras_cd}"
        
        if self.controlador.ganador:
            self.texto_turno.text = f"¡GANARON LAS {self.controlador.ganador.upper()}!"
            self.texto_turno.color = arcade.color.BLUE
            self.texto_turno.font_size = 20
            arcade.draw_lrbt_rectangle_filled(0, SCREEN_WIDTH, 0, SCREEN_HEIGHT, (255, 255, 255, 100))
        elif self.controlador.fase_quitar:
            self.texto_turno.text = f"Turno: {self.logica.Tur} (¡QUITA UNA CANICA!)"
            self.texto_turno.color = arcade.color.RED
            self.texto_turno.font_size = 16
        else:
            self.texto_turno.text = f"Turno: {self.logica.Tur}"
            self.texto_turno.color = arcade.color.BLACK
            self.texto_turno.font_size = 16
            
        self.texto_turno.draw()
        self.texto_blancas.draw()
        self.texto_negras.draw()
        self.texto_boton_r.draw()