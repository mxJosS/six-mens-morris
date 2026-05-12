# src/main.py
import arcade
from views import MenuView, SCREEN_WIDTH, SCREEN_HEIGHT, SCREEN_TITLE

def main():
    """ Programa principal """
    window = arcade.Window(SCREEN_WIDTH, SCREEN_HEIGHT, SCREEN_TITLE)
 
    menu_view = MenuView()
    window.show_view(menu_view)
    
    arcade.run()

if __name__ == "__main__":
    main()
    
