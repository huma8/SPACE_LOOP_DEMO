import pygame
import sys
from settings import *
from levels import Level



class Game:
    def __init__(self):
        pygame.init()
        self.screen = pygame.display.set_mode((SCREEN_SIZES[0], SCREEN_SIZES[1]))
        self.title = pygame.display.set_caption("SPACE LOOP")
        self.display_surface = pygame.display.get_surface()
        self.clock = pygame.time.Clock()
        self.is_running = False

        #mouse a resim takip ettirmek yerine yapılabilecek bir şey. BURAYA BİR BAK!
        pygame.mouse.set_cursor(pygame.cursors.broken_x)


        self.current_level = Level()


        #BURASI OYUNCUYA YOLLAMAN İÇİN GEREKLİ-------------------------------
        self.keys = None
        self.mouse_pos = None
        self.mouse_button = None



    def start(self):
        self.is_running = True
        while self.is_running:
            self.handle_events()
            if GAME_MODE == "PLAY":
                self.update()
                self.draw()
            self.clock.tick(FPS)



    # BU OYUN DURUMLARI UZERINE CALISILACAK!
    def handle_events(self):
        global GAME_MODE
        
        for event in pygame.event.get():
            if event.type == pygame.QUIT:
                self.is_running = False
                pygame.quit()
                sys.exit()
            
            if event.type == pygame.MOUSEMOTION:
                self.mouse_pos = event.pos

            if event.type == pygame.KEYDOWN:
                if event.key == pygame.K_ESCAPE and GAME_MODE == "MENU":
                    pygame.quit()
                    sys.exit()
                elif event.key == pygame.K_ESCAPE and GAME_MODE != "MENU":
                    GAME_MODE = "MENU"
                elif event.key == pygame.K_TAB and GAME_MODE != "INVENTORY":
                    GAME_MODE = "INVENTORY"
                elif event.key == pygame.K_TAB and GAME_MODE == "INVENTORY":
                    GAME_MODE = "PLAY"

        self.mouse_button = pygame.mouse.get_pressed()
        self.keys = pygame.key.get_pressed()
        """
            #MENU
            if GAME_MODE == "MENU":
                if event.type == pygame.MOUSEMOTION:
                    pass
                elif event.type == pygame.MOUSEBUTTONDOWN:
                    pass



            #PLAY
            elif GAME_MODE == "PLAY":
                if event.type == pygame.MOUSEMOTION:
                    #self.mouse_pos = event.pos
                    pass
                elif event.type == pygame.MOUSEBUTTONDOWN:
                    pass
            """



    def update(self):
        if GAME_MODE == "PLAY":
            self.current_level.update()
            self.current_level.handle_events(self.keys, self.mouse_pos, self.mouse_button)

    def draw(self):
        if GAME_MODE == "PLAY":
            self.current_level.draw(self.display_surface)
            pygame.display.flip()  # Use flip() instead of update() for better performance



if __name__ == "__main__":
    game = Game()
    game.start()


